# QueuePulse – Real-Time Smart Queue & SLA Predictor

<p align="center">
  <strong>A Real-Time Queue Management System with Intelligent Wait-Time Prediction</strong>
  <br/>
  Reduce waiting uncertainty. Improve service efficiency. Deliver smarter customer experiences.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-orange" alt="Frontend">
  <img src="https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Communication-SSE-green" alt="SSE">
  <img src="https://img.shields.io/badge/Dependencies-Zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Status-Active-success" alt="Project Status">
</p>

---

## 📌 Overview

**QueuePulse** is a real-time smart queue management web application designed to streamline customer flow and improve service efficiency across clinics, banks, service centers, and campus help desks.

Traditional queue systems often leave customers waiting without knowing their position or estimated waiting time. Meanwhile, staff members face challenges managing multiple service counters, handling urgent requests, and monitoring service-level agreements (SLAs).

QueuePulse addresses these challenges through a centralized platform that synchronizes customer check-ins, live queue updates, counter operations, and service monitoring in real time.

The application provides three dedicated interfaces — Customer Kiosk, Live Display Board, and Staff Operations Console — all connected through a real-time event-driven backend.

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

QueuePulse follows a lightweight client-server architecture powered by Python, SQLite, and Server-Sent Events (SSE).

The system consists of three independent frontend interfaces connected to a centralized backend. The backend manages queue operations, priority handling, wait-time estimation, and SLA monitoring.

### Architecture Diagram

```mermaid
flowchart TB
    U["Customers and Staff"]

    subgraph FRONTEND["Frontend Interfaces"]
        K["Customer Kiosk<br/>Self Check-In"]
        D["Live Display<br/>Queue Announcements"]
        S["Staff Console<br/>Counter Operations"]
    end

    subgraph BACKEND["Python Backend"]
        API["HTTP Request Handler"]
        QE["Queue Management Engine"]
        ETA["Wait-Time Prediction Engine"]
        SLA["SLA Monitoring Engine"]
        SSE["Server-Sent Events<br/>Real-Time Updates"]
    end

    DB[("SQLite Database")]

    U --> K
    U --> S

    K --> API
    S --> API
    D <-->|"Live Event Stream"| SSE

    API --> QE
    QE --> ETA
    QE --> SLA

    QE <--> DB
    ETA --> DB
    SLA --> DB

    QE --> SSE
    ETA --> SSE
    SLA --> SSE

    SSE --> K
    SSE --> D
    SSE --> S
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Customer Kiosk | Customer check-in and ticket generation |
| Live Display | Shows real-time queue and counter updates |
| Staff Console | Manages ticket dispatch and counter operations |
| Python Backend | Processes application requests and business logic |
| Queue Engine | Handles ticket creation, priority, and queue operations |
| ETA Engine | Estimates customer waiting times |
| SLA Engine | Monitors waiting duration and escalation conditions |
| SQLite | Stores persistent application data |
| SSE | Delivers real-time updates to connected browser clients |

### Real-Time Data Flow

1. A customer checks in through the Customer Kiosk.
2. The backend generates a digital ticket and stores queue information.
3. The Queue Engine processes ticket priority and queue position.
4. The ETA Engine calculates the estimated waiting time.
5. The SLA Engine monitors waiting duration.
6. SSE broadcasts relevant updates to connected interfaces.
7. The Live Display and Staff Console update automatically.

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

*Note: Update this structure if your actual repository uses different folder or file names.*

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

---

## 🧪 Testing and Validation

QueuePulse can be evaluated
