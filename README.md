# Threat Monitoring & Alert Management Platform

## Project Overview
A Django-based backend system designed to ingest security events and automatically generate alerts for High/Critical severity threats. Built for Cyethack Solutions assignment.

## Features
* **Event Ingestion:** Secure API to receive logs from external sources.
* **Automated Alerts:** Signals automatically convert high-severity events into actionable alerts.
* **Role-Based Access:** * **Admins:** Full access (Create, View, Update Status).
    * **Analysts:** Read-only access to alerts.
* **Security:** JWT Authentication and input validation.

## Tech Stack
* Python 3.10 / Django 5.x
* Django REST Framework (DRF)
* PostgreSQL (or SQLite for local dev)
* Docker & Docker Compose

## Setup Instructions

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-link>
    cd cyethack_assignment
    ```

2.  **Create Virtual Environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run Migrations:**
    ```bash
    python manage.py migrate
    ```

5.  **Create Admin User:**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run Server:**
    ```bash
    python manage.py runserver
    ```

## API Endpoints
* **POST** `/api/auth/login/` - Get JWT Access Token
* **POST** `/api/events/` - Ingest a new security event
* **GET** `/api/alerts/` - List all alerts (Admins/Analysts)
* **PATCH** `/api/alerts/<id>/` - Update alert status (Admins only)

## Assumptions
* Events are ingested via trusted sources (simulated via API).
* Alert resolution is a manual process performed by Admins.