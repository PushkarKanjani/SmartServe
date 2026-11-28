# SmartServe

**Production-grade hyperlocal home services marketplace** — 4-portal web platform built as a minor project for PDEU ICT.

Pushkar Kanjani (23BIT153) · Aastha Hotwani (23BIT095) · Guide: Dr. Deepak Kumar Sharma

---

## What it is

SmartServe lets customers in Indian cities book home services (electricians, cleaners, beauticians, appliance repair, etc.) through a verified, real-time tracked, fraud-proof flow. We built it after using Urban Company, Justdial, and NoBroker and finding them either too rigid, untrackable, or unverified.

**457 services · 14 categories · 4 portals · FSM booking lifecycle · 2-stage OTP · Dual-engine OCR KYC**

---

## Repo Structure

```
SmartServe/
├── backend/                  # FastAPI core (Python 3.11, SQLAlchemy 2.0, Pydantic V2)
├── customer-frontend/        # Customer booking portal  (React 18, Vite, Tailwind, Leaflet)
├── provider-frontend/        # Provider workspace       (React 18, Vite, Geolocation API)
├── admin-frontend/           # Admin control tower      (React 18, Recharts)
├── landing/                  # Landing gateway          (React 18, Vite)
│
├── docs/
│   ├── assets/
│   │   ├── diagrams/         # Architecture, DFD, Class, FSM, Sequence, Flowchart (PNG)
│   │   ├── logos/            # PDEU logo, branding assets
│   │   └── screenshots/      # App screenshots (desktop + mobile), report screenshots
│   ├── presentations/        # Final and mid-sem .pptx / .pdf
│   ├── reports/
│   │   ├── final/            # SmartServe_Final_Minor_Project_Report.docx
│   │   └── mid-sem/          # Mid-semester evaluation reports
│   └── specs/                # Functional spec, theme guide, differentiators, build notes
│
├── scripts/
│   ├── report/               # Python scripts that generate the .docx report + diagrams
│   └── *.py                  # Other build / presentation scripts
│
├── .github/                  # CI/CD workflows
├── docker-compose.yml        # 5-service compose (backend :8000, customer :5174, admin :5173, provider :5175, kafka :9092)
├── render.yaml               # Render.com deployment config
└── .env.example              # Environment variable template
```

---

## Running Locally

```bash
# Copy and fill in environment variables
cp .env.example backend/.env

# Start all services
docker compose up --build

# Portals
# Customer  → http://localhost:5174
# Admin     → http://localhost:5173
# Provider  → http://localhost:5175
# Backend   → http://localhost:8000/docs
```

---

## Key Features

| Feature | Detail |
|---------|--------|
| **Booking FSM** | 8 states (REQUESTED → ASSIGNED → ACCEPTED → ON_THE_WAY → ARRIVED → STARTED → COMPLETED / CANCELLED), strict guard conditions |
| **2-Stage OTP** | Start OTP at doorstep + Completion OTP after work — prevents arrival fraud |
| **Dual-Engine OCR** | PaddleOCR (primary) + EasyOCR (fallback) for Aadhaar, PAN, trade license verification |
| **Live GPS Tracking** | WebSocket coordinate streaming → Leaflet map with route polylines and ETA |
| **Combined Booking** | Atomic multi-service cart (up to 5 cross-category services), 5% bundle discount, single visit |
| **7-Day Warranty** | Auto-activated on COMPLETED; 1-tap rework claim triggers re-dispatch |
| **Gamification** | Spin-the-Wheel vouchers (Swiggy / Zomato / Blinkit) on booking confirmation |
| **Trilingual I18n** | English / Hindi / Gujarati — all portals, instant toggle |
| **COD Audit** | Provider marks cash collected; admin reconciliation desk with discrepancy flagging |

---

## Tech Stack

**Backend:** Python 3.11, FastAPI, SQLAlchemy 2.0, Pydantic V2, Uvicorn, PostgreSQL / SQLite  
**Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Leaflet.js, Recharts  
**Infrastructure:** Docker Compose, Apache Kafka (port 9092), Nginx reverse proxy  
**OCR:** PaddleOCR, EasyOCR, Levenshtein fuzzy matching  
