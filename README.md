# QueuePulse – Real-Time Smart Queue & SLA Predictor

<p align="center">
  **A Real-Time Queue Management System with Intelligent Wait-Time Prediction**
  
  Reduce waiting uncertainty. Improve service efficiency. Deliver smarter customer experiences.
</p>

---

## 📌 Overview

**QueuePulse** is a real-time smart queue management web application designed to streamline customer flow and improve service efficiency across clinics, banks, service centers, and campus help desks.

Traditional queue systems often leave customers waiting without knowing their position or estimated waiting time. Meanwhile, staff members face challenges managing multiple service counters, handling urgent requests, and monitoring service-level agreements (SLAs).

QueuePulse addresses these challenges through a centralized platform that synchronizes customer check-ins, live queue updates, counter operations, and service monitoring in real time.

The application provides three dedicated interfaces — a Customer Kiosk, Live Display Board, and Staff Operations Console — all connected through a real-time event-driven backend.

## 🎯 Problem Statement

Traditional queue management systems commonly face the following problems:

- Customers have limited visibility into their queue position.
- Waiting-time estimates are often unavailable or inaccurate.
- Staff members struggle to distribute requests across multiple counters.
- Urgent customer requests may not receive timely attention.
- Service delays and SLA violations can go unnoticed.

**QueuePulse provides a centralized, real-time solution to improve queue transparency, operational control, and service delivery.**

## ✨ Key Features

### 1. Customer Kiosk – Self-Service Check-In

- Self-service customer registration.
- Digital ticket generation.
- Priority selection:
  - Standard
  - Express
  - Priority
  - Urgent
- Dynamic estimated waiting time (ETA).
- Live queue position updates.
- Digital ticket pass for customer reference.

### 2. Live TV Display – Real-Time Queue Board

- Live waiting-room queue display.
- High-contrast dark-mode interface.
- Real-time ticket announcements.
- Web Audio API announcement chimes.
- Live service counter status.
- Automatic synchronization with queue updates.

### 3. Staff Operations Console – Queue Control

- Multi-counter queue management.
- Call Next customer functionality.
- Complete service requests.
- Mark customers as No-Show.
- Recall previously called tickets.
- Pause and Resume counter operations.
- Monitor active and waiting tickets.
- Live service performance monitoring.

### 4. Intelligent SLA Monitoring

- Automatic SLA escalation alerts.
- Detect requests waiting for 10 minutes or longer.
- Highlight delayed and urgent requests.
- Monitor service performance.
- Improve visibility into potential SLA breaches.

### 5. Dynamic Wait-Time Prediction

- Estimate customer waiting times.
- Calculate queue positions.
- Consider priority levels during queue processing.
- Update waiting estimates as queue conditions change.

### 6. Real-Time Service Analytics

- Live HTML5 Canvas telemetry chart.
- Monitor queue activity.
- Visualize service operations.
- Track changes in queue performance.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python 3 |
| Database | SQLite |
| Real-Time Communication | Server-Sent Events (SSE) |
| Data Visualization | HTML5 Canvas |
| Audio Notifications | Web Audio API |
| HTTP Server | Python Standard Library |
| Development Tools | VS Code, Git, GitHub |

**Zero external dependencies:** The application uses Python's standard library and SQLite, without requiring external Python packages or frontend frameworks.

## 🏗️ System Architecture

QueuePulse follows a lightweight client-server architecture with Server-Sent Events (SSE) for real-time communication.

```text
                    CUSTOMERS / STAFF
                           |
                           v
                  FRONTEND INTERFACES
                           |
           +---------------+---------------+
           |               |               |
           v               v               v
       CUSTOMER        LIVE DISPLAY      STAFF
        KIOSK             BOARD         CONSOLE
           |               |               |
           +---------------+---------------+
                           |
                           v
                    PYTHON BACKEND
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
        QUEUE ENGINE   SLA MONITORING   ETA ENGINE
             |             |             |
             +-------------+-------------+
                           |
                           v
                       SQLITE DB
                           |
                           v
                  SERVER-SENT EVENTS
                           |
                           v
                 REAL-TIME CLIENT UPDATES
```

## 🔄 Real-Time Communication

QueuePulse uses **Server-Sent Events (SSE)** to deliver live server-to-client updates.

Whenever queue operations change, connected browser interfaces receive updated information without requiring manual page refreshes.

The real-time synchronization supports:

- Customer ticket updates.
- Live queue position changes.
- Counter status updates.
- Ticket call announcements.
- SLA escalation notifications.
- Waiting-room display synchronization.

SSE provides server-to-client communication, while customer and staff actions are submitted through HTTP requests.

## 📂 Project Structure

```text
queuepulse-realtime-app/
│
├── app.py                 # Python application entry point
│
├── static/                # Frontend static assets
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── database/              # SQLite database files
│
├── README.md              # Project documentation
│
└── .gitignore             # Git ignored files
```

*The structure above is a suggested documentation layout. Adjust it to match your actual repository folders and filenames.*

## ⚙️ Installation and Setup

QueuePulse is designed for simple local execution without installing external dependencies.

### Prerequisites

- Python 3.10 or later.
- A modern web browser.
- Git (optional, for cloning the repository).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd queuepulse-realtime-app
```

### Step 3: Start the Application

```bash
python app.py
```

The application server will start locally on port `8000`.

### Step 4: Open the Application

Open the following URLs in your browser:

| Interface | URL | Purpose |
|---|---|---|
| Customer Kiosk | http://127.0.0.1:8000/#kiosk | Customer check-in and ticket generation |
| Live Display | http://127.0.0.1:8000/#display | Real-time waiting-room display |
| Staff Console | http://127.0.0.1:8000/#staff | Staff queue and counter management |

### Step 5: Test Real-Time Synchronization

For the best demonstration:

1. Open the Customer Kiosk in one browser tab.
2. Open the Live Display in another tab.
3. Open the Staff Console in a third tab.
4. Generate a customer ticket using the Kiosk.
5. Observe the ticket appearing on the Live Display.
6. Use the Staff Console to call and complete the ticket.
7. Observe the updates across the connected interfaces.

**No manual refresh is required for real-time updates.**

## 💡 Real-World Applications

QueuePulse can be adapted for several service environments:

| Industry | Application |
|---|---|
| Healthcare | Patient registration and consultation queues |
| Banking | Customer service counters |
| Government Offices | Public service request management |
| Educational Institutions | Campus help desks and administration |
| Service Centers | Customer support and service allocation |

## 🚀 Future Enhancements

- [ ] SMS and WhatsApp ticket notifications.
- [ ] QR-code-based customer check-in.
- [ ] Advanced machine-learning-based wait-time prediction.
- [ ] Historical queue performance analytics.
- [ ] Admin dashboard with downloadable reports.
- [ ] Cloud-based deployment.
- [ ] Multi-branch queue management.
- [ ] Customer feedback and service ratings.
- [ ] Advanced SLA performance reports.

## 🔐 Design Considerations

- Lightweight backend architecture.
- Persistent data storage using SQLite.
- Real-time client synchronization.
- Separate interfaces for customers and staff.
- Priority-based queue handling.
- Automated service monitoring.

## 🎓 Project Information

| Detail | Description |
|---|---|
| Project Name | QueuePulse |
| Project Type | Real-Time Web Application |
| Domain | Queue Management and Service Optimization |
| Frontend | HTML, CSS, JavaScript |
| Backend | Python |
| Database | SQLite |
| Communication | Server-Sent Events |
| Architecture | Client-Server Architecture |
| Dependencies | Python Standard Library |

## 👩‍💻 Developer

**Bhanusri Manukonda**

Computer Science and Engineering Student | Aspiring Software Developer

- GitHub: [bhanusri-manukonda](https://github.com/bhanusri-manukonda)

---

## ⭐ Support

If you find QueuePulse useful or interesting, consider giving this repository a ⭐ on GitHub.

Suggestions, feedback, and contributions are welcome.

**QueuePulse – Making Every Wait Smarter.**
