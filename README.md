# 🚦 QueuePulse – Real-Time Smart Queue & SLA Predictor

**Reduce Waiting. Improve Service. Manage Queues Smarter.**

A real-time queue management system with intelligent wait-time prediction, priority-based ticket handling, live service updates, and SLA monitoring.

QueuePulse helps organizations manage customer flow, improve service coordination, and deliver a more transparent waiting experience.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-orange" alt="Frontend">
  <img src="https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Communication-SSE-green" alt="SSE">
  <img src="https://img.shields.io/badge/Dependencies-Zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Status-Active-success" alt="Project Status">
</p>

**🎫 Digital Ticketing • ⏱️ Dynamic Wait-Time Estimation • ⚡ Real-Time Updates**

**🚦 Priority Queue Management • 📊 Service Analytics • 🔔 SLA Monitoring**

---

## 📑 Table of Contents

- [About the Project](#-about-the-project)
- [Project Objectives](#-project-objectives)
- [Project Highlights](#-project-highlights)
- [Features](#-features)
- [Customer Experience](#-customer-experience)
- [Staff Operations Console](#️-staff-operations-console)
- [Technology Stack](#️-technology-stack)
- [Technical Skills Demonstrated](#-technical-skills-demonstrated)
- [Project Architecture](#️-project-architecture)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Application Interfaces](#-application-interfaces)
- [Real-Time Communication](#-real-time-communication)
- [Queue and SLA Management](#-queue-and-sla-management)
- [Testing and Validation](#-testing-and-validation)
- [Future Enhancements](#-future-enhancements)
- [Conclusion](#-conclusion)
- [Developer](#-developer)

---

## 📌 About the Project

**QueuePulse** is a full-stack real-time queue management web application developed to improve customer waiting experiences and simplify service operations.

Traditional queue systems often leave customers uncertain about their waiting time and queue position. Staff members may also face difficulties managing multiple counters, handling priority requests, and identifying service delays.

QueuePulse addresses these challenges through a centralized digital platform that connects customers, service counters, and staff members.

The application provides three dedicated interfaces:

- **Customer Kiosk:** Allows customers to register and generate digital tickets.
- **Live Display Board:** Shows real-time queue information and ticket announcements.
- **Staff Operations Console:** Allows staff members to manage tickets and service counters.

The application uses Python for backend operations, SQLite for persistent data storage, and Server-Sent Events (SSE) for real-time communication between connected interfaces.

## 🎯 Project Objectives

The main objectives of QueuePulse are:

- Develop a complete real-time queue management application.
- Simplify customer registration through digital ticket generation.
- Provide live queue positions and estimated waiting times.
- Implement priority-based customer handling.
- Support multiple service counters.
- Monitor service delays through SLA escalation.
- Synchronize customer, display, and staff interfaces.
- Improve operational efficiency and customer experience.

## 🎯 Project Highlights

| Feature | Description |
|---|---|
| 🎫 Digital Ticketing | Generate tickets through customer self-service check-in |
| 🚦 Priority Management | Support Standard, Express, Priority, and Urgent requests |
| ⏱️ Wait-Time Estimation | Calculate dynamic estimated waiting times |
| 🔄 Real-Time Updates | Synchronize connected interfaces using SSE |
| 📺 Live Display | Show queue information and ticket announcements |
| ⚙️ Staff Console | Manage customer tickets and service counters |
| 🔔 SLA Monitoring | Detect requests waiting for 10 minutes or longer |
| 📊 Service Analytics | Visualize queue activity using HTML5 Canvas |
| 🔊 Audio Notifications | Provide announcement chimes through Web Audio API |
| 🗄️ Data Persistence | Store application information using SQLite |

---

## ✨ Features

### 🎫 1. Customer Kiosk – Self-Service Check-In

The Customer Kiosk provides a simple interface for customers to register and receive digital queue tickets.

Features include:

- Self-service customer registration.
- Digital ticket generation.
- Priority selection.
- Automatic queue position calculation.
- Dynamic estimated waiting time.
- Live ticket information.
- Digital ticket pass for customer reference.

**Available Priority Categories**

| Priority | Description |
|---|---|
| Standard | Regular customer requests |
| Express | Faster service category |
| Priority | Higher-priority customer requests |
| Urgent | Requests requiring immediate attention |

### 📺 2. Live TV Display – Real-Time Queue Board

The Live Display provides a centralized view of waiting-room operations.

Features include:

- Real-time waiting-room queue display.
- High-contrast dark-mode interface.
- Ticket announcements.
- Web Audio API announcement chimes.
- Live service counter status.
- Automatic synchronization with queue updates.

This interface helps customers identify which tickets are being served and which counters are active.

### ⚙️ 3. Staff Operations Console – Queue Control

The Staff Operations Console provides tools for managing customer requests and service counters.

Features include:

- Multi-counter queue management.
- Call Next customer functionality.
- Complete service requests.
- Mark customers as No-Show.
- Recall previously called tickets.
- Pause and Resume counter operations.
- Monitor active and waiting tickets.
- View live service performance information.

### ⏱️ 4. Dynamic Wait-Time Prediction

QueuePulse estimates customer waiting times based on the current queue conditions.

Features include:

- Estimated waiting-time calculation.
- Queue position tracking.
- Priority-aware queue processing.
- Dynamic waiting-time updates.
- Improved visibility into expected service delays.

### 🚨 5. Intelligent SLA Monitoring

The SLA Monitoring Engine helps identify customers who have been waiting longer than the configured threshold.

Features include:

- Automatic SLA escalation alerts.
- Detection of requests waiting for 10 minutes or longer.
- Highlighting delayed and urgent requests.
- Monitoring service performance.
- Improving visibility into potential SLA breaches.

### 📊 6. Real-Time Service Analytics

QueuePulse provides visual information about queue activity.

Features include:

- HTML5 Canvas telemetry chart.
- Queue activity monitoring.
- Service-operation visualization.
- Visual tracking of queue performance changes.

### 🔊 7. Audio Notifications

The Live Display uses the Web Audio API to provide announcement chimes.

This helps make ticket announcements more noticeable in a waiting-room environment.

---

## 🧑‍💻 Customer Experience

The customer-facing application is organized around a dedicated self-service check-in interface and a live queue display.

| Interface | Route | Description |
|---|---|---|
| Customer Kiosk | `/#kiosk` | Customer registration and digital ticket generation |
| Live Display | `/#display` | Real-time queue and counter information |
| Staff Console | `/#staff` | Ticket management and counter operations |

*These are the application interface routes used in the project.*

## ⚙️ Staff Operations Console

The Staff Operations Console centralizes queue-management operations.

| Module | Purpose |
|---|---|
| Queue Overview | View waiting and active tickets |
| Call Next | Select the next eligible customer |
| Complete Service | Mark a customer request as completed |
| No-Show Management | Mark customers who do not respond |
| Recall Ticket | Recall a previously called ticket |
| Counter Management | Pause and resume service counters |
| SLA Monitoring | Identify delayed customer requests |
| Performance Monitoring | Observe queue and service activity |

The staff interface helps coordinate service operations through one centralized dashboard.

---

## 🛠️ Technology Stack

### 🎨 Frontend

HTML5 CSS3 JavaScript Canvas

| Technology | Purpose |
|---|---|
| HTML5 | Structure of the application interfaces |
| CSS3 | Styling, layouts, and responsive presentation |
| JavaScript | Frontend interactions and application logic |
| HTML5 Canvas | Real-time queue activity visualization |
| Web Audio API | Audio announcement chimes |

### ⚙️ Backend

Python SQLite SSE

| Technology | Purpose |
|---|---|
| Python 3 | Backend application logic |
| Python HTTP Server | Handles application HTTP requests |
| SQLite | Persistent application data storage |
| Server-Sent Events | Real-time server-to-client communication |
| Python Standard Library | Backend functionality without external packages |

### 🔧 Development Tools

| Tool | Purpose |
|---|---|
| Visual Studio Code | Application development |
| Git | Version control |
| GitHub | Source-code hosting and project documentation |
| Web Browser | Application execution and testing |

**Zero External Dependencies:** QueuePulse uses Python's standard library and SQLite without requiring external Python packages or frontend frameworks.

---

## 🧠 Technical Skills Demonstrated

### 1. Full-Stack Web Development

- Developing frontend interfaces using HTML, CSS, and JavaScript.
- Building backend application logic using Python.
- Connecting frontend interfaces to backend operations.
- Organizing application functionality into separate modules.

### 2. Database Management

- Working with SQLite.
- Storing application data persistently.
- Managing queue-related information.
- Connecting backend operations with database storage.

### 3. Real-Time Communication

- Understanding Server-Sent Events.
- Establishing server-to-client event streams.
- Synchronizing multiple browser interfaces.
- Updating queue information without manual page refreshes.

### 4. Queue Management Logic

- Generating digital customer tickets.
- Managing priority categories.
- Calculating queue positions.
- Estimating waiting times.
- Managing ticket status changes.

### 5. Service Monitoring

- Implementing SLA threshold monitoring.
- Identifying delayed requests.
- Displaying escalation notifications.
- Monitoring service operations.

### 6. Data Visualization and Browser APIs

- Creating Canvas-based telemetry charts.
- Working with the Web Audio API.
- Building interactive browser interfaces.
- Displaying live application information.

### 7. Development and Testing

- Organizing project files.
- Running a Python web application locally.
- Testing multiple application interfaces.
- Using Git and GitHub for version control.

---

## 🏗️ Project Architecture

QueuePulse follows a lightweight client-server architecture.

The frontend contains three dedicated interfaces connected to a centralized Python backend. The backend processes customer actions, manages queue operations, communicates with SQLite, and broadcasts updates through Server-Sent Events.

### System Architecture Diagram

```text
                  CUSTOMERS / STAFF
                         |
                         v
          +-------------------------------+
          |       FRONTEND INTERFACES     |
          |-------------------------------|
          |                               |
          |       Customer Kiosk          |
          |       Live Display            |
          |       Staff Console           |
          |                               |
          +---------------+---------------+
                          |
                          | HTTP Requests
                          |
                          v
          +-------------------------------+
          |         PYTHON BACKEND       |
          |-------------------------------|
          |                               |
          |      HTTP Request Handler     |
          |               |               |
          |               v               |
          |      Queue Management Engine  |
          |          /          \         |
          |         v            v        |
          |    ETA Engine     SLA Engine  |
          |          \          /         |
          |           v        v          |
          |       SSE Event System        |
          |                               |
          +---------------+---------------+
                          |
                          v
                   +-------------+
                   |   SQLite    |
                   |  Database   |
                   +-------------+

            SSE broadcasts updates to:
              Kiosk | Display | Staff
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Customer Kiosk | Customer check-in and ticket generation |
| Live Display | Displays live queue and counter information |
| Staff Console | Manages tickets and service operations |
| Python Backend | Processes application requests and business logic |
| HTTP Request Handler | Handles client requests |
| Queue Engine | Manages ticket creation, priority, and queue operations |
| ETA Engine | Calculates estimated waiting times |
| SLA Engine | Monitors waiting duration and escalation conditions |
| SQLite | Stores persistent application data |
| SSE | Sends real-time updates to connected browser clients |

### Example Request and Update Flow

```text
Customer Registration
        |
        v
Python Backend
        |
        v
Generate Digital Ticket
        |
        v
Store Queue Information
        |
        v
Queue Management Engine
        |
        +--------------------+
        |                    |
        v                    v
   ETA Calculation      SLA Monitoring
        |                    |
        +---------+----------+
                  |
                  v
            SSE Broadcast
                  |
       +----------+----------+
       |          |          |
       v          v          v
     Kiosk      Display     Staff
```

---

## 📂 Project Structure

```text
queuepulse-realtime-app/
│
├── app.py                 # Python application entry point
│
├── static/                # Frontend static assets
│   ├── index.html         # Application interface
│   ├── style.css          # Application styling
│   └── script.js          # Frontend functionality
│
├── database/              # SQLite database files
│
├── README.md              # Project documentation
│
└── .gitignore             # Git ignored files
```

*This is the documented project structure. Keep the names aligned with the actual files and folders in your GitHub repository.*

---

## 🚀 Installation and Setup

Follow these steps to run QueuePulse locally.

### 1. Prerequisites

Install the following:

- Python 3.10 or newer.
- A modern web browser.
- Git (optional).

Verify your Python installation:

```bash
python --version
```

Verify Git installation:

```bash
git --version
```

### 2. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 3. Navigate to the Project Directory

```bash
cd queuepulse-realtime-app
```

### 4. Start the Backend Application

```bash
python app.py
```

The Python application server will start locally on port `8000`.

### 5. Open the Application

Visit the following addresses in your browser:

| Interface | Local URL |
|---|---|
| Customer Kiosk | http://127.0.0.1:8000/#kiosk |
| Live Display | http://127.0.0.1:8000/#display |
| Staff Console | http://127.0.0.1:8000/#staff |

### 6. Test the Application

For the best demonstration:

1. Open the Customer Kiosk in one browser tab.
2. Open the Live Display in another browser tab.
3. Open the Staff Console in a third browser tab.
4. Register a customer and generate a ticket.
5. Observe the ticket appearing on the Live Display.
6. Use the Staff Console to call the customer.
7. Complete the service request.
8. Verify that the connected interfaces receive updates.

**No manual page refresh is required for real-time updates.**

*The setup instructions assume that your application entry point is `app.py` and that it starts the server on port 8000.*

---

## 🔄 Real-Time Communication

QueuePulse uses **Server-Sent Events (SSE)** to deliver real-time updates from the Python backend to connected browser interfaces.

Whenever queue operations change, the backend can broadcast updated information to the connected clients.

### Communication Flow

| Operation | Communication |
|---|---|
| Customer Check-In | HTTP request to backend |
| Ticket Creation | Backend queue operation |
| Queue Updates | SSE event broadcast |
| Counter Updates | SSE event broadcast |
| Ticket Announcements | SSE event broadcast |
| SLA Alerts | SSE event broadcast |

SSE provides server-to-client communication, while customer and staff actions are submitted through HTTP requests.

---

## 🚦 Queue and SLA Management

### Priority-Based Queue Management

QueuePulse supports four priority categories:

- Standard
- Express
- Priority
- Urgent

The Queue Management Engine processes tickets according to the application's priority rules.

### Dynamic Wait-Time Estimation

The ETA Engine estimates waiting times using current queue conditions and priority-based processing.

The estimated waiting time can change as tickets are created, called, completed, or otherwise updated.

### SLA Monitoring

The SLA Monitoring Engine checks customer waiting duration.

**Configured escalation threshold: 10 minutes or longer.**

Requests reaching this threshold can be highlighted for staff attention.

*The displayed waiting-time estimates are application calculations, not guaranteed predictions of actual service completion times.*

---

## 🧪 Testing and Validation

QueuePulse can be evaluated through functional testing, queue-operation testing, and real-time synchronization testing.

### Testing Areas

| Test Case | Action | Expected Result |
|---|---|---|
| Customer Registration | Register a customer | Digital ticket is generated |
| Priority Selection | Select a priority | Selected category is assigned |
| Queue Position | Generate multiple tickets | Queue positions are updated |
| Wait-Time Estimation | Add customers to the queue | Estimated waiting time is displayed |
| Live Synchronization | Open multiple interfaces | Updates appear without manual refresh |
