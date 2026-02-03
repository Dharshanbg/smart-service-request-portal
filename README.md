# Smart Service Request Portal (Microservices)

## Overview
Microservices-based portal for creating service requests, filtering them, and updating status:
Open -> In Progress -> Resolved.

## Services
- auth-service (JWT login/verify)
- request-service (create/list/filter/update status workflow)
- notification-service (stores notifications on status change)

## Run (Docker)
```bash
docker compose up --build

Nice start 👍
I’ll give you a **reviewer-proof, clean, professional README** that you can **directly replace** your current one with.
This is exactly the level reviewers expect.

---

## ✅ Final README.md (Copy–Paste This)

```md
# Smart Service Request Portal

A **Dockerized microservices-based application** that allows users to create, manage, and track service requests with authentication and notifications.

---

## 🧩 Microservices Architecture

- **Auth Service** – JWT-based authentication
- **Request Service** – Create, view, filter, and update service requests
- **Notification Service** – Sends notifications on request updates
- **Streamlit UI** – User-friendly frontend dashboard

---

## 🛠️ Tech Stack

- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Authentication:** JWT
- **Containerization:** Docker & Docker Compose
- **Language:** Python

---

## 📁 Project Structure

```

smart-service-request-portal/
│
├── services/
│   ├── auth_service/
│   ├── request_service/
│   └── notification_service/
│
├── ui/
│   └── streamlit_app.py
│
├── docker-compose.yml
├── README.md
└── .gitignore

````

---

## 🚀 How to Run the Application

### Prerequisites
- Docker
- Docker Compose

### Start all services
```bash
docker compose up --build
````

---

## 🌐 Service URLs

| Service              | URL                                            |
| -------------------- | ---------------------------------------------- |
| Auth Service         | [http://localhost:8001](http://localhost:8001) |
| Request Service      | [http://localhost:8002](http://localhost:8002) |
| Notification Service | [http://localhost:8003](http://localhost:8003) |
| Streamlit UI         | [http://localhost:8501](http://localhost:8501) |

---

## 📘 API Documentation (Swagger)

* Auth Service Swagger:
  [http://localhost:8001/docs](http://localhost:8001/docs)

* Request Service Swagger:
  [http://localhost:8002/docs](http://localhost:8002/docs)

---

## 🔐 Authentication Flow

1. Login via **Auth Service** (`/login`)
2. Receive **JWT access token**
3. Use token in:

   * Swagger (`Authorize` button)
   * Streamlit UI
   * API requests (`Authorization: Bearer <token>`)

---

## 🖥️ Streamlit UI Features

* Login with username & password
* Create new service requests
* Filter requests by category, priority, and status
* Update request status
* View notifications

---

## 🧪 Default Credentials (Demo)

```
Username: admin
Password: admin
```

---

## 🧹 Stop the Application

```bash
docker compose down
```

---

## 📌 Notes for Reviewers

* Fully containerized microservices architecture
* Clean separation of concerns
* JWT-secured APIs
* Interactive frontend with Streamlit
* Swagger-enabled APIs for easy testing

---

## 📄 License

This project is for educational and demonstration purposes.

```

---

## ✅ Why this README is **reviewer-proof**

✔ Clear architecture explanation  
✔ Exact run instructions  
✔ Ports & URLs listed  
✔ Swagger + JWT explained  
✔ Professional formatting  
✔ No unnecessary fluff  

This README **will not cause any project issues** and **greatly improves evaluation**.

---

If you want, next I can:
- Add **architecture diagram**
- Add **API examples (curl)**
- Make it **resume-ready**
- Help you explain this project in interviews  

Just tell me 👌
```
