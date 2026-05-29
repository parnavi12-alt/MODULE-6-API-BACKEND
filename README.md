# Backend Monitoring System

## Overview

This project is a backend monitoring system built using FastAPI.
It allows:

- Node registration
- Alert creation
- Alert filtering by severity
- Real-time alert broadcasting using WebSocket

---

## Technologies Used

- Python
- FastAPI
- WebSocket
- Uvicorn

---

## Features

### 1. Register Nodes
POST /nodes

### 2. Get Nodes
GET /nodes

### 3.Create Alerts
POST /alerts

### 4.Get Alerts
GET /alerts

### 5.Filter alerts
GET /alerts?severity=high

### 6.WebSocket Broadcasting
/ws/alerts
