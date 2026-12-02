#!/usr/bin/env python3
"""
QueuePulse — Real-Time Smart Queue & Wait-Time Management Server
Pure Python 3 standard library: ThreadingHTTPServer + SQLite + Server-Sent Events (SSE).
"""

import json
import mimetypes
import os
import queue
import sqlite3
import threading
import time
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
DB_PATH = os.path.join(BASE_DIR, "queuepulse.db")

PRIORITY_WEIGHTS = {
    "urgent": 3,
    "priority": 2,
    "standard": 1,
    "express": 1,
}

CATEGORY_PREFIX = {
    "urgent": "U",
    "priority": "P",
    "standard": "S",
    "express": "E",
}

DEFAULT_AVG_SERVICE_SEC = 180  # 3 minutes baseline before real completions arrive
SLA_THRESHOLD_SEC = 600        # 10 minutes wait SLA warning


class EventBroker:
    """Thread-safe Server-Sent Events (SSE) broadcaster."""

    def __init__(self):
        self._lock = threading.Lock()
        self._clients: list[queue.Queue] = []

    def subscribe(self) -> queue.Queue:
        q: queue.Queue = queue.Queue(maxsize=50)
        with self._lock:
            self._clients.append(q)
        return q

    def unsubscribe(self, q: queue.Queue):
        with self._lock:
            if q in self._clients:
                self._clients.remove(q)

    def publish(self, event_type: str, payload: dict):
        message = f"event: {event_type}\ndata: {json.dumps(payload)}\n\n"
        with self._lock:
            dead = []
            for client in self._clients:
                try:
                    client.put_nowait(message)
                except queue.Full:
                    dead.append(client)
            for d in dead:
                self._clients.remove(d)


broker = EventBroker()
db_lock = threading.Lock()


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_code TEXT NOT NULL,
                customer_name TEXT NOT NULL,
                phone TEXT DEFAULT '',
                category TEXT NOT NULL,
                notes TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'waiting',
                counter_id INTEGER DEFAULT NULL,
                created_at REAL NOT NULL,
                called_at REAL DEFAULT NULL,
                completed_at REAL DEFAULT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS counters (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                specialty TEXT NOT NULL DEFAULT 'All Services',
                status TEXT NOT NULL DEFAULT 'open',
                current_ticket_id INTEGER DEFAULT NULL
            )
            """
        )
        cur.execute("SELECT COUNT(*) FROM counters")
        if cur.fetchone()[0] == 0:
            cur.executemany(
                "INSERT INTO counters (id, name, specialty, status) VALUES (?, ?, ?, ?)",
                [
                    (1, "Counter 1", "General & Express", "open"),
                    (2, "Counter 2", "Priority & Urgent", "open"),
                    (3, "Counter 3", "All Services", "open"),
                ],
            )
        conn.commit()
        conn.close()


def now_ts() -> float:
    return time.time()


def iso_now(ts: float | None) -> str | None:
    if ts is None:
        return None
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat()


def compute_avg_service_sec(conn: sqlite3.Connection) -> float:
    rows = conn.execute(
        """
        SELECT (completed_at - called_at) AS dur
        FROM tickets
        WHERE status = 'completed' AND called_at IS NOT NULL AND completed_at IS NOT NULL
        ORDER BY completed_at DESC
        LIMIT 20
        """
    ).fetchall()
    durs = [r["dur"] for r in rows if r["dur"] and 5 <= r["dur"] <= 3600]
    if not durs:
        return float(DEFAULT_AVG_SERVICE_SEC)
    return round(sum(durs) / len(durs), 1)


def sort_waiting_key(row: sqlite3.Row):
    # Higher priority weight first, then older ticket (FIFO within priority).
    weight = PRIORITY_WEIGHTS.get(row["category"], 1)
    # Auto-boost standard/express tickets breaching SLA threshold
    age = now_ts() - row["created_at"]
    if age >= SLA_THRESHOLD_SEC and weight < 2:
        weight = 2
    return (-weight, row["created_at"])


def build_state() -> dict:
    with db_lock:
        conn = get_conn()
        current_time = now_ts()
        avg_service_sec = compute_avg_service_sec(conn)

        counters = [dict(r) for r in conn.execute("SELECT * FROM counters ORDER BY id").fetchall()]
        open_counters = max(1, sum(1 for c in counters if c["status"] == "open"))

        waiting_rows = conn.execute(
            "SELECT * FROM tickets WHERE status = 'waiting'"
        ).fetchall()
        waiting_sorted = sorted(waiting_rows, key=sort_waiting_key)

        waiting_list = []
        for idx, r in enumerate(waiting_sorted):
            wait_elapsed = max(0, int(current_time - r["created_at"]))
            est_wait_sec = int(((idx + 1) / open_counters) * avg_service_sec)
            waiting_list.append(
                {
                    "id": r["id"],
                    "ticket_code": r["ticket_code"],
                    "customer_name": r["customer_name"],
                    "phone": r["phone"],
                    "category": r["category"],
                    "notes": r["notes"],
                    "status": r["status"],
                    "position": idx + 1,
                    "wait_elapsed_sec": wait_elapsed,
                    "est_wait_sec": est_wait_sec,
                    "sla_breach": wait_elapsed >= SLA_THRESHOLD_SEC,
                    "created_at": r["created_at"],
                }
            )

        serving_rows = conn.execute(
            "SELECT * FROM tickets WHERE status = 'serving' ORDER BY called_at DESC"
        ).fetchall()
        serving_by_id = {r["id"]: dict(r) for r in serving_rows}

        for c in counters:
            tid = c["current_ticket_id"]
            ticket = serving_by_id.get(tid)
            if ticket:
                ticket["service_elapsed_sec"] = max(0, int(current_time - (ticket["called_at"] or current_time)))
            c["ticket"] = ticket

        recent_rows = conn.execute(
            """
            SELECT * FROM tickets
            WHERE status IN ('completed', 'skipped')
            ORDER BY COALESCE(completed_at, called_at, created_at) DESC
            LIMIT 12
            """
        ).fetchall()
        recent_list = [dict(r) for r in recent_rows]

        completed_today = conn.execute(
            "SELECT COUNT(*) FROM tickets WHERE status = 'completed'"
        ).fetchone()[0]
        skipped_today = conn.execute(
            "SELECT COUNT(*) FROM tickets WHERE status = 'skipped'"
        ).fetchone()[0]

        # Hourly / recent completion durations for mini telemetry chart
        durations = conn.execute(
            """
            SELECT ticket_code, category,
                   ROUND(completed_at - called_at, 1) AS service_sec,
                   ROUND(called_at - created_at, 1) AS wait_sec
            FROM tickets
            WHERE status = 'completed' AND called_at IS NOT NULL AND completed_at IS NOT NULL
            ORDER BY completed_at DESC
            LIMIT 10
            """
        ).fetchall()
        telemetry = [dict(r) for r in reversed(durations)]

        conn.close()

        return {
            "server_time": current_time,
            "avg_service_sec": avg_service_sec,
            "sla_threshold_sec": SLA_THRESHOLD_SEC,
            "open_counters": open_counters,
            "counters": counters,
            "waiting": waiting_list,
            "recent": recent_list,
            "telemetry": telemetry,
            "stats": {
                "waiting_count": len(waiting_list),
                "serving_count": len(serving_by_id),
                "completed_count": completed_today,
                "skipped_count": skipped_today,
                "sla_alerts": sum(1 for w in waiting_list if w["sla_breach"]),
            },
        }


def broadcast_state(announcement: dict | None = None):
    state = build_state()
    if announcement:
        state["announcement"] = announcement
    broker.publish("state", state)
    return state


def next_ticket_code(conn: sqlite3.Connection, category: str) -> str:
    prefix = CATEGORY_PREFIX.get(category, "S")
    count = conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
    return f"{prefix}-{101 + count}"


class QueueHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format, *args):
        # Clean concise logging
        pass

    def _send_json(self, status: int, data: dict):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/state":
            self._send_json(HTTPStatus.OK, build_state())
            return

        if path == "/api/events":
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.end_headers()

            client_q = broker.subscribe()
            try:
                # Send initial snapshot immediately
                initial = f"event: state\ndata: {json.dumps(build_state())}\n\n"
                self.wfile.write(initial.encode("utf-8"))
                self.wfile.flush()

                while True:
                    try:
                        msg = client_q.get(timeout=15)
                        self.wfile.write(msg.encode("utf-8"))
                        self.wfile.flush()
                    except queue.Empty:
                        # Keep-alive heartbeat comment
                        self.wfile.write(b": heartbeat\n\n")
                        self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
                pass
            finally:
                broker.unsubscribe(client_q)
            return

        # Serve static files
        if path == "/" or path == "":
            rel_path = "index.html"
        else:
            rel_path = path.lstrip("/")

        safe_path = os.path.normpath(os.path.join(STATIC_DIR, rel_path))
        if not safe_path.startswith(os.path.abspath(STATIC_DIR)) or not os.path.isfile(safe_path):
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
            return

        mime_type, _ = mimetypes.guess_type(safe_path)
        mime_type = mime_type or "application/octet-stream"
        with open(safe_path, "rb") as f:
            content = f.read()

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", f"{mime_type}; charset=utf-8" if mime_type.startswith("text/") or mime_type == "application/javascript" else mime_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self._read_json()
        except Exception:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON"})
            return

        if path == "/api/tickets":
            name = (body.get("customer_name") or "").strip()
            category = (body.get("category") or "standard").strip().lower()
            phone = (body.get("phone") or "").strip()
            notes = (body.get("notes") or "").strip()

            if not name:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Customer name is required"})
                return
            if category not in CATEGORY_PREFIX:
                category = "standard"

            with db_lock:
                conn = get_conn()
                code = next_ticket_code(conn, category)
                ts = now_ts()
                cur = conn.execute(
                    """
                    INSERT INTO tickets (ticket_code, customer_name, phone, category, notes, status, created_at)
                    VALUES (?, ?, ?, ?, ?, 'waiting', ?)
                    """,
                    (code, name, phone, category, notes, ts),
                )
                ticket_id = cur.lastrowid
                conn.commit()
                conn.close()

            state = broadcast_state()
            created = next((t for t in state["waiting"] if t["id"] == ticket_id), None)
            self._send_json(HTTPStatus.CREATED, {"ticket": created, "state": state})
            return

        if path == "/api/counters/call-next":
            counter_id = int(body.get("counter_id") or 1)
            announcement = None

            with db_lock:
                conn = get_conn()
                counter = conn.execute("SELECT * FROM counters WHERE id = ?", (counter_id,)).fetchone()
                if not counter:
                    conn.close()
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Counter not found"})
                    return

                ts = now_ts()
                # Complete any currently serving ticket at this counter
                if counter["current_ticket_id"]:
                    conn.execute(
                        "UPDATE tickets SET status = 'completed', completed_at = ? WHERE id = ? AND status = 'serving'",
                        (ts, counter["current_ticket_id"]),
                    )

                waiting_rows = conn.execute("SELECT * FROM tickets WHERE status = 'waiting'").fetchall()
                if not waiting_rows:
                    conn.execute(
                        "UPDATE counters SET current_ticket_id = NULL, status = 'open' WHERE id = ?",
                        (counter_id,),
                    )
                    conn.commit()
                    conn.close()
                    state = broadcast_state()
                    self._send_json(HTTPStatus.OK, {"called": None, "state": state})
                    return

                next_row = sorted(waiting_rows, key=sort_waiting_key)[0]
                conn.execute(
                    "UPDATE tickets SET status = 'serving', counter_id = ?, called_at = ? WHERE id = ?",
                    (counter_id, ts, next_row["id"]),
                )
                conn.execute(
                    "UPDATE counters SET current_ticket_id = ?, status = 'open' WHERE id = ?",
                    (next_row["id"], counter_id),
                )
                conn.commit()
                announcement = {
                    "ticket_code": next_row["ticket_code"],
                    "customer_name": next_row["customer_name"],
                    "counter_id": counter_id,
                    "counter_name": counter["name"],
                    "category": next_row["category"],
                    "ts": ts,
                }
                conn.close()

            state = broadcast_state(announcement=announcement)
            self._send_json(HTTPStatus.OK, {"called": announcement, "state": state})
            return

        if path == "/api/counters/complete":
            counter_id = int(body.get("counter_id") or 1)
            action = (body.get("action") or "completed").strip().lower()
            if action not in ("completed", "skipped"):
                action = "completed"

            with db_lock:
                conn = get_conn()
                counter = conn.execute("SELECT * FROM counters WHERE id = ?", (counter_id,)).fetchone()
                if not counter:
                    conn.close()
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Counter not found"})
                    return

                ts = now_ts()
                if counter["current_ticket_id"]:
                    conn.execute(
                        "UPDATE tickets SET status = ?, completed_at = ? WHERE id = ?",
                        (action, ts, counter["current_ticket_id"]),
                    )
                conn.execute(
                    "UPDATE counters SET current_ticket_id = NULL WHERE id = ?",
                    (counter_id,),
                )
                conn.commit()
                conn.close()

            state = broadcast_state()
            self._send_json(HTTPStatus.OK, {"state": state})
            return

        if path == "/api/counters/toggle":
            counter_id = int(body.get("counter_id") or 1)
            with db_lock:
                conn = get_conn()
                counter = conn.execute("SELECT * FROM counters WHERE id = ?", (counter_id,)).fetchone()
                if not counter:
                    conn.close()
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Counter not found"})
                    return
                new_status = "paused" if counter["status"] == "open" else "open"
                conn.execute("UPDATE counters SET status = ? WHERE id = ?", (new_status, counter_id))
                conn.commit()
                conn.close()
            state = broadcast_state()
            self._send_json(HTTPStatus.OK, {"state": state})
            return

        if path == "/api/counters/recall":
            counter_id = int(body.get("counter_id") or 1)
            with db_lock:
                conn = get_conn()
                row = conn.execute(
                    """
                    SELECT c.name AS counter_name, t.ticket_code, t.customer_name, t.category
                    FROM counters c
                    JOIN tickets t ON t.id = c.current_ticket_id
                    WHERE c.id = ?
                    """,
                    (counter_id,),
                ).fetchone()
                conn.close()
            if not row:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "No active ticket at this counter"})
                return
            announcement = {
                "ticket_code": row["ticket_code"],
                "customer_name": row["customer_name"],
                "counter_id": counter_id,
                "counter_name": row["counter_name"],
                "category": row["category"],
                "ts": now_ts(),
                "recall": True,
            }
            state = broadcast_state(announcement=announcement)
            self._send_json(HTTPStatus.OK, {"recalled": announcement, "state": state})
            return

        if path == "/api/tickets/cancel":
            ticket_id = int(body.get("ticket_id") or 0)
            with db_lock:
                conn = get_conn()
                conn.execute(
                    "UPDATE tickets SET status = 'skipped', completed_at = ? WHERE id = ? AND status = 'waiting'",
                    (now_ts(), ticket_id),
                )
                conn.commit()
                conn.close()
            state = broadcast_state()
            self._send_json(HTTPStatus.OK, {"state": state})
            return

        if path == "/api/demo/seed":
            ts = now_ts()
            with db_lock:
                conn = get_conn()
                # Seed a few historical completions for realistic wait-time predictions + active queue
                sample_completed = [
                    ("S-95", "Aarav Patel", "standard", ts - 1800, ts - 1500, ts - 1340),
                    ("E-96", "Maya Lin", "express", ts - 1400, ts - 1220, ts - 1100),
                    ("P-97", "Liam Vance", "priority", ts - 1100, ts - 980, ts - 790),
                    ("S-98", "Sofia Rossi", "standard", ts - 900, ts - 700, ts - 510),
                ]
                for code, name, cat, c_at, cal_at, comp_at in sample_completed:
                    conn.execute(
                        """
                        INSERT INTO tickets (ticket_code, customer_name, category, status, counter_id, created_at, called_at, completed_at)
                        VALUES (?, ?, ?, 'completed', 1, ?, ?, ?)
                        """,
                        (code, name, cat, c_at, cal_at, comp_at),
                    )

                sample_waiting = [
                    ("Elena Rostova", "urgent", "Chest pain / immediate triage", ts - 220),
                    ("Marcus Chen", "priority", "Senior citizen priority check-in", ts - 410),
                    ("Priya Nair", "standard", "Document verification", ts - 650),
                    ("Noah Williams", "express", "Prescription pickup", ts - 190),
                    ("Zara Al-Mansoor", "standard", "Account onboarding", ts - 95),
                ]
                for name, cat, notes, c_at in sample_waiting:
                    code = next_ticket_code(conn, cat)
                    conn.execute(
                        """
                        INSERT INTO tickets (ticket_code, customer_name, category, notes, status, created_at)
                        VALUES (?, ?, ?, ?, 'waiting', ?)
                        """,
                        (code, name, cat, notes, c_at),
                    )
                conn.commit()
                conn.close()

            state = broadcast_state()
            self._send_json(HTTPStatus.OK, {"state": state})
            return

        if path == "/api/demo/reset":
            with db_lock:
                conn = get_conn()
                conn.execute("DELETE FROM tickets")
                conn.execute("UPDATE counters SET current_ticket_id = NULL, status = 'open'")
                conn.commit()
                conn.close()
            state = broadcast_state()
            self._send_json(HTTPStatus.OK, {"state": state})
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Unknown endpoint"})


def run_server(port: int = 8000):
    init_db()
    server = ThreadingHTTPServer(("127.0.0.1", port), QueueHandler)
    print(f"QueuePulse Real-Time Server running at http://127.0.0.1:{port}")
    print("Open multiple tabs to test live SSE sync:")
    print(f"  - Customer Kiosk:   http://127.0.0.1:{port}/#kiosk")
    print(f"  - Waiting Room TV:  http://127.0.0.1:{port}/#display")
    print(f"  - Staff Console:    http://127.0.0.1:{port}/#staff")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down QueuePulse...")
        server.server_close()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    run_server(port)
