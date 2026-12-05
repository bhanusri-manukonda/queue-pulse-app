# QueuePulse – Real-Time Smart Queue & SLA Predictor

\<p align="center">
&#x20; \<strong>A Real-Time Queue Management System with Intelligent Wait-Time Prediction\</strong>
&#x20; \<br/>
&#x20; Reduce waiting uncertainty. Improve service efficiency. Deliver smarter customer experiences.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python\&logoColor=white)" alt="Python">
&#x20; \<img src="[https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-orange](https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-orange)" alt="Frontend">
&#x20; \<img src="[https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite\&logoColor=white)" alt="SQLite">
&#x20; \<img src="[https://img.shields.io/badge/Communication-SSE-green](https://img.shields.io/badge/Communication-SSE-green)" alt="SSE">
&#x20; \<img src="[https://img.shields.io/badge/Dependencies-Zero-brightgreen](https://img.shields.io/badge/Dependencies-Zero-brightgreen)" alt="Zero Dependencies">
&#x20; \<img src="[https://img.shields.io/badge/Status-Active-success](https://img.shields.io/badge/Status-Active-success)" alt="Project Status">
\</p>

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Project Objectives](#-project-objectives)
- [Key Features](#-key-features)
- [Technology Stack](#️-technology-stack)
- [System Architecture](#️-system-architecture)
- [Real-Time Communication](#-real-time-communication)
- [Project Structure](#-project-structure)
- [Installation and Setup](#️-installation-and-setup)
- [Testing and Validation](#-testing-and-validation)
- [Expected Outcomes](#-expected-outcomes)
- [Future Enhancements](#-future-enhancements)
- [Conclusion](#-conclusion)
- [Project Information](#-project-information)

---

## 📌 Overview

**QueuePulse** is a real-time smart queue management web application designed to streamline customer flow and improve service efficiency across clinics, banks, service centers, and campus help desks.

Traditional queue systems often leave customers waiting without knowing their position or estimated waiting time. Meanwhile, staff members face challenges managing multiple service counters, handling urgent requests, and monitoring service-level agreements (SLAs).

QueuePulse addresses these challenges through a centralized platform that synchronizes customer check-ins, live queue updates, counter operations, and service monitoring in real time.

The application provides three dedicated interfaces — **Customer Kiosk, Live Display Board, and Staff Operations Console** — all connected through a real-time event-driven backend.

## 🎯 Problem Statement

Traditional queue management systems commonly face the following problems:

- Customers have limited visibility into their queue position.
- Waiting-time estimates are often unavailable or inaccurate.
- Staff members struggle to distribute requests across multiple counters.
- Urgent customer requests may not receive timely attention.
- Service delays and SLA violations can go unnoticed.

**QueuePulse provides a centralized, real-time solution to improve queue transparency, operational control, and service delivery.**

## 🎯 Project Objectives

The primary objectives of QueuePulse are:

- To simplify customer registration through a digital check-in system.
- To provide real-time queue position and estimated waiting times.
- To support priority-based customer handling.
- To improve staff coordination across multiple service counters.
- To identify delayed requests through SLA monitoring.
- To provide a synchronized view of queue operations.
- To reduce manual queue-management effort and improve customer experience.

---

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

| Category                | Technologies             |
| ----------------------- | ------------------------ |
| Frontend                | HTML5, CSS3, JavaScript  |
| Backend                 | Python 3                 |
| Database                | SQLite                   |
| Real-Time Communication | Server-Sent Events (SSE) |
| Data Visualization      | HTML5 Canvas             |
| Audio Notifications     | Web Audio API            |
| HTTP Server             | Python Standard Library  |
| Development Tools       | VS Code, Git, GitHub     |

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

| Component      | Responsibility                                          |
| -------------- | ------------------------------------------------------- |
| Customer Kiosk | Customer check-in and ticket generation                 |
| Live Display   | Shows real-time queue and counter updates               |
| Staff Console  | Manages ticket dispatch and counter operations          |
| Python Backend | Processes application requests and business logic       |
| Queue Engine   | Handles ticket creation, priority, and queue operations |
| ETA Engine     | Estimates customer waiting times                        |
| SLA Engine     | Monitors waiting duration and escalation conditions     |
| SQLite         | Stores persistent application data                      |
| SSE            | Delivers real-time updates to connected browser clients |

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

---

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

| Interface      | URL                                                              | Purpose                                 |
| -------------- | ---------------------------------------------------------------- | --------------------------------------- |
| Customer Kiosk | [http://127.0.0.1:8000/#kiosk](http://127.0.0.1:8000/#kiosk)     | Customer check-in and ticket generation |
| Live Display   | [http://127.0.0.1:8000/#display](http://127.0.0.1:8000/#display) | Real-time waiting-room display          |
| Staff Console  | [http://127.0.0.1:8000/#staff](http://127.0.0.1:8000/#staff)     | Staff queue and counter management      |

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

QueuePulse can be evaluated through functional testing, real-time synchronization testing, and operational workflow validation.

### Testing Scenarios

| Test Case             | Action                                         | Expected Result                           |
| --------------------- | ---------------------------------------------- | ----------------------------------------- |
| Customer Registration | Register a new customer                        | A unique digital ticket is generated      |
| Priority Selection    | Select a priority category                     | Ticket is assigned the selected priority  |
| Queue Position        | Generate multiple tickets                      | Queue positions are updated               |
| Wait-Time Estimation  | Add customers to the queue                     | Estimated waiting time is displayed       |
| Live Synchronization  | Open multiple interfaces                       | Updates appear without manual refresh     |
| Call Next             | Staff selects Call Next                        | Next eligible customer is called          |
| Complete Ticket       | Staff completes a service request              | Ticket status changes to completed        |
| No-Show Handling      | Staff marks a ticket as No-Show                | Ticket is updated accordingly             |
| Counter Management    | Pause or resume a counter                      | Counter status is reflected in the system |
| SLA Monitoring        | Keep a ticket waiting for 10 minutes or longer | SLA escalation alert is triggered         |

### Validation Checklist

- [ ] Customer registration works correctly.
- [ ] Digital tickets are generated successfully.
- [ ] Priority-based queue processing works.
- [ ] Estimated waiting time is displayed.
- [ ] Live Display receives queue updates.
- [ ] Staff can call and complete tickets.
- [ ] No-Show and Recall operations work.
- [ ] Counter pause and resume operations work.
- [ ] SLA alerts are displayed when applicable.
- [ ] Data is stored and retrieved using SQLite.

*Testing results should be marked complete only after each scenario has been executed successfully.*

## 📊 Expected Outcomes

QueuePulse aims to deliver the following improvements:

- **Improved Transparency:** Customers can understand their queue position and estimated waiting time.
- **Better Service Coordination:** Staff can manage multiple counters through one centralized interface.
- **Faster Issue Identification:** SLA monitoring highlights delayed requests.
- **Real-Time Visibility:** Queue changes are reflected across connected interfaces.
- **Reduced Manual Work:** Digital ticketing simplifies customer registration and queue operations.
- **Better Customer Experience:** Clearer communication helps reduce uncertainty during waiting periods.

## 🚀 Future Enhancements

QueuePulse can be extended with additional capabilities to make it more intelligent, scalable, and suitable for real-world deployment.

Potential future improvements include:

- Machine learning-based wait-time prediction using historical queue data.
- Advanced analytics and service-performance reports.
- SMS and email notifications for customers.
- QR-code-based ticket verification.
- Role-based authentication for staff and administrators.
- Cloud database integration for multi-location deployments.
- Mobile-friendly customer check-in.
- Advanced priority and counter-allocation strategies.

These are proposed enhancements and are not claimed as existing features.

---

## 🏁 Conclusion

**QueuePulse – Real-Time Smart Queue & SLA Predictor** demonstrates how a simple digital platform can improve traditional queue-management processes through real-time communication, intelligent queue handling, and service monitoring.

By combining a self-service Customer Kiosk, a synchronized Live Display, and a Staff Operations Console, the system provides a centralized approach to managing customer flow.

The integration of Python, SQLite, JavaScript, and Server-Sent Events demonstrates the practical application of full-stack development concepts, database management, event-driven communication, and real-time user-interface updates.

More than a basic ticket-generation application, QueuePulse represents an approach toward making everyday service experiences more transparent, organized, and efficient.

**Less waiting uncertainty. Smarter queue management. Better service experiences.**

---

## 👩‍💻 Project Information

| Detail               | Information                                                     |
| -------------------- | --------------------------------------------------------------- |
| Project Name         | QueuePulse – Real-Time Smart Queue & SLA Predictor              |
| Project Category     | Full Stack Web Development                                      |
| Frontend             | HTML, CSS, JavaScript                                           |
| Backend              | Python                                                          |
| Database             | SQLite                                                          |
| Real-Time Technology | Server-Sent Events (SSE)                                        |
| Development Tools    | VS Code, Git, GitHub                                            |
| Developer            | **Bhanusri Manukonda**                                          |
| GitHub               | [View My GitHub Profile](https://github.com/bhanusri-manukonda) |

### About the Developer

I am a Computer Science and Engineering student passionate about software development, full-stack technologies, and building practical solutions to real-world problems.

Through QueuePulse, I explored how frontend development, Python backend programming, database integration, and real-time communication can work together to create a useful web application.

This project represents my continuous learning, technical growth, and interest in developing software that solves practical challenges.

\<p align="center">
&#x20; \<strong>Designed and Developed with 💙 by Bhanusri Manukonda\</strong>
&#x20; \<br/>
&#x20; \<em>Building practical solutions through code, creativity, and continuous learning.\</em>
\</p>

---

\<p align="center">
&#x20; ⭐ If you find this project interesting, consider giving the repository a star!
&#x20; \<br/>
&#x20; Thank you for visiting QueuePulse!
\</p>
