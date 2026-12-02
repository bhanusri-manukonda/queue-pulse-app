const stateStore = {
  data: null,
  myTicketId: Number(localStorage.getItem("queuepulse_ticket_id")) || null,
  soundEnabled: true,
  lastAnnouncementTs: 0,
};

const el = (id) => document.getElementById(id);

function formatDuration(sec) {
  const s = Math.max(0, Math.round(sec || 0));
  const m = Math.floor(s / 60);
  const r = s % 60;
  if (m >= 60) {
    const h = Math.floor(m / 60);
    return `${h}h ${m % 60}m`;
  }
  return `${m}m ${String(r).padStart(2, "0")}s`;
}

function escapeHtml(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function showToast(msg) {
  const container = el("toastContainer");
  const node = document.createElement("div");
  node.className = "toast";
  node.textContent = msg;
  container.appendChild(node);
  setTimeout(() => node.remove(), 3600);
}

function playChime() {
  if (!stateStore.soundEnabled) return;
  try {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtx) return;
    const ctx = new AudioCtx();
    const notes = [523.25, 659.25, 783.99];
    notes.forEach((freq, i) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.value = freq;
      const start = ctx.currentTime + i * 0.11;
      gain.gain.setValueAtTime(0.001, start);
      gain.gain.exponentialRampToValueAtTime(0.14, start + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.001, start + 0.32);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(start);
      osc.stop(start + 0.34);
    });
  } catch {
    // Browser autoplay policies may block sound before user interaction
  }
}

async function apiPost(url, payload = {}) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await res.json();
  if (!res.ok) {
    throw new Error(data.error || "Request failed");
  }
  if (data.state) {
    applyState(data.state);
  }
  return data;
}

function setView(viewName) {
  const valid = ["kiosk", "display", "staff"];
  const target = valid.includes(viewName) ? viewName : "kiosk";
  document.body.dataset.view = target;
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.target === target);
  });
  document.querySelectorAll(".view").forEach((sec) => {
    sec.classList.toggle("active", sec.id === `view-${target}`);
  });
  if (window.location.hash !== `#${target}`) {
    history.replaceState(null, "", `#${target}`);
  }
  if (target === "staff" && stateStore.data) {
    drawTelemetryChart(stateStore.data.telemetry || []);
  }
}

function renderKiosk(state) {
  el("kioskWaitingCount").textContent = state.stats.waiting_count;
  el("kioskOpenCounters").textContent = state.open_counters;
  el("kioskAvgService").textContent = formatDuration(state.avg_service_sec);

  // Up next preview
  const upNext = state.waiting.slice(0, 5);
  const upNextEl = el("kioskUpNext");
  if (!upNext.length) {
    upNextEl.innerHTML = `<div class="muted">Queue is currently empty.</div>`;
  } else {
    upNextEl.innerHTML = upNext
      .map(
        (t) => `
        <div class="up-next-item">
          <div>
            <strong>${escapeHtml(t.ticket_code)}</strong> &middot; ${escapeHtml(t.customer_name)}
            <span class="badge badge-${escapeHtml(t.category)}">${escapeHtml(t.category)}</span>
          </div>
          <span class="muted">ETA ${formatDuration(t.est_wait_sec)}</span>
        </div>`
      )
      .join("");
  }

  // My active ticket pass
  const card = el("myTicketCard");
  const waitingMatch = state.waiting.find((t) => t.id === stateStore.myTicketId);
  const servingCounter = state.counters.find((c) => c.ticket && c.ticket.id === stateStore.myTicketId);

  if (servingCounter) {
    card.className = "card ticket-pass pass-active";
    card.innerHTML = `
      <div class="pass-top">
        <span class="badge badge-${escapeHtml(servingCounter.ticket.category)}">NOW SERVING</span>
        <strong>${escapeHtml(servingCounter.name)}</strong>
      </div>
      <div class="pass-code">${escapeHtml(servingCounter.ticket.ticket_code)}</div>
      <div>${escapeHtml(servingCounter.ticket.customer_name)} — Please proceed to <strong>${escapeHtml(servingCounter.name)}</strong> now!</div>
    `;
  } else if (waitingMatch) {
    card.className = "card ticket-pass pass-active";
    card.innerHTML = `
      <div class="pass-top">
        <span class="badge badge-${escapeHtml(waitingMatch.category)}">${escapeHtml(waitingMatch.category)}</span>
        <span>Live Digital Pass</span>
      </div>
      <div class="pass-code">${escapeHtml(waitingMatch.ticket_code)}</div>
      <div>${escapeHtml(waitingMatch.customer_name)}</div>
      <div class="pass-stats">
        <div><span>Position</span><strong>#${waitingMatch.position}</strong></div>
        <div><span>Waited</span><strong>${formatDuration(waitingMatch.wait_elapsed_sec)}</strong></div>
        <div><span>Est. Wait</span><strong>${formatDuration(waitingMatch.est_wait_sec)}</strong></div>
      </div>
      <button class="btn btn-ghost btn-sm" style="color:#fff;border-color:rgba(255,255,255,0.28)" onclick="cancelMyTicket(${waitingMatch.id})">Leave Queue</button>
    `;
  } else {
    if (stateStore.myTicketId) {
      localStorage.removeItem("queuepulse_ticket_id");
      stateStore.myTicketId = null;
    }
    card.className = "card ticket-pass empty";
    card.innerHTML = `
      <div class="empty-pass">
        <div class="pass-icon">🎫</div>
        <h3>No Active Ticket</h3>
        <p>Submit the check-in form to receive your real-time digital pass, live position, and ETA countdown.</p>
      </div>
    `;
  }
}

function renderDisplay(state) {
  el("tvQueueTotal").textContent = `${state.stats.waiting_count} Waiting`;
  el("tvAvgWait").textContent = formatDuration(state.avg_service_sec);
  el("tvOpenCount").textContent = state.open_counters;
  el("tvCompletedCount").textContent = state.stats.completed_count;

  const countersGrid = el("tvCountersGrid");
  countersGrid.innerHTML = state.counters
    .map((c) => {
      const t = c.ticket;
      return `
        <div class="tv-counter-card ${t ? "serving" : ""}">
          <div class="tv-counter-name">${escapeHtml(c.name)} &bull; ${escapeHtml(c.status.toUpperCase())}</div>
          ${
            t
              ? `<div class="tv-ticket-big">${escapeHtml(t.ticket_code)}</div>
                 <div>${escapeHtml(t.customer_name)}</div>
                 <div><span class="badge badge-${escapeHtml(t.category)}">${escapeHtml(t.category)}</span></div>`
              : `<div class="tv-ticket-big" style="color:#475569">READY</div>
                 <div style="color:#64748b">${c.status === "paused" ? "Counter paused" : "Awaiting next ticket"}</div>`
          }
        </div>
      `;
    })
    .join("");

  const waitEl = el("tvWaitingList");
  const topWaiting = state.waiting.slice(0, 8);
  waitEl.innerHTML = topWaiting.length
    ? topWaiting
        .map(
          (w) => `
          <div class="tv-wait-row">
            <div>
              <strong>#${w.position} &nbsp; ${escapeHtml(w.ticket_code)}</strong>
              <div style="font-size:0.82rem;color:#94a3b8">${escapeHtml(w.customer_name)}</div>
            </div>
            <div style="text-align:right">
              <span class="badge badge-${escapeHtml(w.category)}">${escapeHtml(w.category)}</span>
              <div style="font-size:0.78rem;color:#94a3b8;margin-top:4px">~${formatDuration(w.est_wait_sec)}</div>
            </div>
          </div>`
        )
        .join("")
    : `<div class="tv-wait-row" style="color:#64748b">No customers currently waiting</div>`;
}

function renderStaff(state) {
  el("kpiWaiting").textContent = state.stats.waiting_count;
  el("kpiServing").textContent = state.stats.serving_count;
  el("kpiCompleted").textContent = state.stats.completed_count;
  el("kpiAvgTime").textContent = formatDuration(state.avg_service_sec);
  el("kpiSla").textContent = state.stats.sla_alerts;
  el("kpiSlaCard").classList.toggle("has-alerts", state.stats.sla_alerts > 0);

  el("staffCountersGrid").innerHTML = state.counters
    .map((c) => {
      const t = c.ticket;
      return `
        <div class="card">
          <div class="counter-card-head">
            <div>
              <strong>${escapeHtml(c.name)}</strong>
              <div class="muted" style="font-size:0.78rem">${escapeHtml(c.specialty)}</div>
            </div>
            <button class="btn btn-ghost btn-sm" onclick="toggleCounter(${c.id})">
              ${c.status === "open" ? "Pause" : "Resume"}
            </button>
          </div>
          <div class="counter-serving-box">
            ${
              t
                ? `<div style="display:flex;justify-content:space-between;align-items:center">
                     <strong style="font-size:1.35rem">${escapeHtml(t.ticket_code)}</strong>
                     <span class="badge badge-${escapeHtml(t.category)}">${escapeHtml(t.category)}</span>
                   </div>
                   <div style="margin-top:4px">${escapeHtml(t.customer_name)}</div>
                   <div class="muted" style="font-size:0.78rem;margin-top:4px">Serving for ${formatDuration(t.service_elapsed_sec)} ${t.notes ? "&bull; " + escapeHtml(t.notes) : ""}</div>`
                : `<div class="muted">${c.status === "paused" ? "Counter is paused" : "Idle — ready for next ticket"}</div>`
            }
          </div>
          <div class="counter-actions">
            <button class="btn btn-primary btn-sm" onclick="callNext(${c.id})">Call Next</button>
            ${
              t
                ? `<button class="btn btn-success btn-sm" onclick="completeTicket(${c.id}, 'completed')">Complete</button>
                   <button class="btn btn-warning btn-sm" onclick="completeTicket(${c.id}, 'skipped')">No-Show</button>
                   <button class="btn btn-ghost btn-sm" onclick="recallTicket(${c.id})">Recall</button>`
                : ""
            }
          </div>
        </div>
      `;
    })
    .join("");

  const tbody = el("staffQueueBody");
  tbody.innerHTML = state.waiting.length
    ? state.waiting
        .map(
          (w) => `
          <tr>
            <td>#${w.position}</td>
            <td><strong>${escapeHtml(w.ticket_code)}</strong></td>
            <td>
              <div>${escapeHtml(w.customer_name)}</div>
              ${w.notes ? `<div class="muted" style="font-size:0.76rem">${escapeHtml(w.notes)}</div>` : ""}
            </td>
            <td>
              <span class="badge badge-${escapeHtml(w.category)}">${escapeHtml(w.category)}</span>
              ${w.sla_breach ? `<span class="badge badge-sla">SLA BOOST</span>` : ""}
            </td>
            <td>${formatDuration(w.wait_elapsed_sec)}</td>
            <td>${formatDuration(w.est_wait_sec)}</td>
            <td>
              <button class="btn btn-danger-outline btn-sm" onclick="cancelTicket(${w.id})">Remove</button>
            </td>
          </tr>`
        )
        .join("")
    : `<tr><td colspan="7" class="muted">No waiting tickets in queue.</td></tr>`;

  const recentEl = el("recentActivityList");
  recentEl.innerHTML = state.recent.length
    ? state.recent
        .map(
          (r) => `
          <div class="recent-item">
            <div><strong>${escapeHtml(r.ticket_code)}</strong> &middot; ${escapeHtml(r.customer_name)}</div>
            <span class="badge ${r.status === "completed" ? "badge-express" : "badge-urgent"}">${escapeHtml(r.status)}</span>
          </div>`
        )
        .join("")
    : `<div class="muted">No completed tickets yet.</div>`;

  if (document.body.dataset.view === "staff") {
    drawTelemetryChart(state.telemetry || []);
  }
}

function drawTelemetryChart(items) {
  const canvas = el("telemetryChart");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  if (!items.length) {
    ctx.fillStyle = "#64748b";
    ctx.font = "14px Inter, sans-serif";
    ctx.fillText("Complete tickets or load demo traffic to view live chart", 32, h / 2);
    return;
  }

  const maxVal = Math.max(60, ...items.map((d) => Number(d.service_sec) || 0));
  const padL = 36;
  const padB = 28;
  const padT = 16;
  const chartW = w - padL - 16;
  const chartH = h - padT - padB;
  const barW = Math.min(34, (chartW / items.length) * 0.62);
  const step = chartW / items.length;

  ctx.strokeStyle = "#e2e8f0";
  ctx.lineWidth = 1;
  for (let i = 0; i <= 3; i++) {
    const y = padT + (chartH / 3) * i;
    ctx.beginPath();
    ctx.moveTo(padL, y);
    ctx.lineTo(w - 10, y);
    ctx.stroke();
  }

  items.forEach((d, idx) => {
    const val = Number(d.service_sec) || 0;
    const bh = Math.max(4, (val / maxVal) * chartH);
    const x = padL + idx * step + (step - barW) / 2;
    const y = padT + chartH - bh;

    ctx.fillStyle = "#2563eb";
    ctx.beginPath();
    ctx.roundRect(x, y, barW, bh, 5);
    ctx.fill();

    ctx.fillStyle = "#0f172a";
    ctx.font = "10px Inter, sans-serif";
    ctx.fillText(`${Math.round(val)}s`, x, Math.max(11, y - 4));

    ctx.fillStyle = "#64748b";
    ctx.fillText(d.ticket_code, x, h - 8);
  });
}

function handleAnnouncement(ann) {
  if (!ann || !ann.ts || ann.ts <= stateStore.lastAnnouncementTs) return;
  stateStore.lastAnnouncementTs = ann.ts;

  const text = `${ann.recall ? "RECALL: " : "NOW CALLING: "}Ticket ${ann.ticket_code} (${ann.customer_name}) → ${ann.counter_name}`;
  el("tvAnnouncementText").textContent = text;
  const banner = el("tvAnnouncement");
  banner.classList.remove("flash");
  void banner.offsetWidth;
  banner.classList.add("flash");

  playChime();
  showToast(text);
}

function applyState(state) {
  stateStore.data = state;
  renderKiosk(state);
  renderDisplay(state);
  renderStaff(state);
  if (state.announcement) {
    handleAnnouncement(state.announcement);
  }
}

// Actions exposed to inline handlers
window.callNext = async (counterId) => {
  try {
    const res = await apiPost("/api/counters/call-next", { counter_id: counterId });
    if (!res.called) showToast("Queue is empty.");
  } catch (err) {
    showToast(err.message);
  }
};

window.completeTicket = async (counterId, action) => {
  try {
    await apiPost("/api/counters/complete", { counter_id: counterId, action });
  } catch (err) {
    showToast(err.message);
  }
};

window.toggleCounter = async (counterId) => {
  try {
    await apiPost("/api/counters/toggle", { counter_id: counterId });
  } catch (err) {
    showToast(err.message);
  }
};

window.recallTicket = async (counterId) => {
  try {
    await apiPost("/api/counters/recall", { counter_id: counterId });
  } catch (err) {
    showToast(err.message);
  }
};

window.cancelTicket = async (ticketId) => {
  try {
    await apiPost("/api/tickets/cancel", { ticket_id: ticketId });
    showToast("Ticket removed from queue.");
  } catch (err) {
    showToast(err.message);
  }
};

window.cancelMyTicket = async (ticketId) => {
  await window.cancelTicket(ticketId);
  localStorage.removeItem("queuepulse_ticket_id");
  stateStore.myTicketId = null;
};

function connectSSE() {
  const badge = el("sseBadge");
  const text = el("sseText");
  const es = new EventSource("/api/events");

  es.onopen = () => {
    badge.className = "sse-badge";
    text.textContent = "Live Sync";
  };

  es.addEventListener("state", (evt) => {
    try {
      const data = JSON.parse(evt.data);
      applyState(data);
    } catch {
      // ignore parse error
    }
  });

  es.onerror = () => {
    badge.className = "sse-badge offline";
    text.textContent = "Reconnecting...";
  };
}

function initUI() {
  // View tabs & URL hash
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => setView(btn.dataset.target));
  });
  const initialHash = window.location.hash.replace("#", "");
  if (initialHash) setView(initialHash);

  // Category radio visual selection
  document.querySelectorAll(".cat-option").forEach((label) => {
    label.addEventListener("click", () => {
      document.querySelectorAll(".cat-option").forEach((l) => l.classList.remove("selected"));
      label.classList.add("selected");
      label.querySelector("input").checked = true;
    });
  });

  // Check-in form submission
  el("checkinForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const customer_name = el("custName").value.trim();
    const phone = el("custPhone").value.trim();
    const notes = el("custNotes").value.trim();
    const category = document.querySelector('input[name="category"]:checked')?.value || "standard";

    try {
      const res = await apiPost("/api/tickets", { customer_name, phone, notes, category });
      if (res.ticket) {
        stateStore.myTicketId = res.ticket.id;
        localStorage.setItem("queuepulse_ticket_id", String(res.ticket.id));
        renderKiosk(res.state);
        showToast(`Ticket ${res.ticket.ticket_code} issued!`);
      }
      el("checkinForm").reset();
      document.querySelectorAll(".cat-option").forEach((l) => l.classList.remove("selected"));
      document.querySelector('.cat-option[data-cat="standard"]').classList.add("selected");
    } catch (err) {
      showToast(err.message);
    }
  });

  // Sound toggle
  el("soundToggleBtn").addEventListener("click", () => {
    stateStore.soundEnabled = !stateStore.soundEnabled;
    el("soundToggleBtn").textContent = `Sound: ${stateStore.soundEnabled ? "ON" : "OFF"}`;
  });

  // Seed & Reset buttons
  const seedHandler = async () => {
    try {
      await apiPost("/api/demo/seed");
      showToast("Demo queue loaded!");
    } catch (err) {
      showToast(err.message);
    }
  };
  el("seedBtnKiosk").addEventListener("click", seedHandler);
  el("seedBtnStaff").addEventListener("click", seedHandler);

  el("resetBtnStaff").addEventListener("click", async () => {
    try {
      await apiPost("/api/demo/reset");
      localStorage.removeItem("queuepulse_ticket_id");
      stateStore.myTicketId = null;
      showToast("Queue reset.");
    } catch (err) {
      showToast(err.message);
    }
  });

  // Live clock + 1-second local elapsed timer refresh
  setInterval(() => {
    el("tvClock").textContent = new Date().toLocaleTimeString();
    if (stateStore.data) {
      stateStore.data.waiting.forEach((w) => {
        w.wait_elapsed_sec += 1;
      });
      stateStore.data.counters.forEach((c) => {
        if (c.ticket) c.ticket.service_elapsed_sec += 1;
      });
      renderKiosk(stateStore.data);
      renderStaff(stateStore.data);
    }
  }, 1000);

  connectSSE();
}

document.addEventListener("DOMContentLoaded", initUI);
