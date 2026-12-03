# QueuePulse — Real-Time Smart Queue & SLA Predictor

A creative real-time web application built with **HTML, CSS, JavaScript, and Python** (zero external dependencies — runs with Python's standard library + SQLite + Server-Sent Events).

## Real-World Problem Solved
Clinics, banks, service centers, and campus help desks lose customer trust when people wait blindly without knowing their position or wait time, while staff struggle to balance counters and spot urgent or SLA-breaching requests.

**QueuePulse** solves this with three synchronized real-time views:
1. **Customer Kiosk (`/#kiosk`)**: Self check-in, priority selection (`Standard`, `Express`, `Priority`, `Urgent`), digital ticket pass, and dynamic wait-time ETA.
2. **Live TV Display (`/#display`)**: High-contrast dark-mode waiting room board with Web Audio chime announcements and live counter status.
3. **Staff Operations Console (`/#staff`)**: Multi-counter dispatch (`Call Next`, `Complete`, `No-Show`, `Recall`, `Pause/Resume`), automatic SLA escalation alerts (>=10 min), and a live HTML5 Canvas service telemetry chart.

## How to Run (Zero Setup)
1. Ensure Python 3.10+ is installed.
2. Open a terminal inside the `queuepulse-realtime-app` folder and run:
   ```bash
   python app.py
   ```
3. Open multiple browser tabs side-by-side to watch live real-time SSE synchronization:
   - `http://127.0.0.1:8000/#kiosk`
   - `http://127.0.0.1:8000/#display`
   - `http://127.0.0.1:8000/#staff`
