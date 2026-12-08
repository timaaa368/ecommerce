# E-Commerce Admin Panel

Admin dashboard for managing products, orders, and customers.

Built with **Vite** + **Vanilla JS** + **Tailwind CSS**.

## Prerequisites

- Node.js 18+
- All backend microservices running:

| Service   | URL                          |
|----------|------------------------------|
| Auth     | http://localhost:8001        |
| User     | http://localhost:8002        |
| Product  | http://localhost:8003        |
| Cart     | http://localhost:8005        |
| Order    | http://localhost:8004        |
| Feed     | http://localhost:8007        |

---

## Setup

```bash
# 1. Install dependencies
npm install

# 2. Start dev server
npm run dev
```

Open http://localhost:3001 in your browser.

---

## Configuration

The frontend uses the local backend URLs by default. To override them, copy
`.env.example` to `.env` and edit the `VITE_API_*` values. Restart Vite after
changing `.env`.

### Mock System

- true → uses localStorage / mock data  
- false → uses real backend API  

---

## Features

- Admin authentication
- Product management (CRUD)
- Customer management
- Order management (partial / mock support)
- Microservice-based API integration
- Mock + real API switching
- Dashboard UI

---

## Project Structure

```
src/
├── config/        # API + mock configuration
├── core/          # Auth, router, event bus
├── services/      # API calls (auth, products, orders, users)
├── pages/         # Admin pages
├── components/    # UI components (sidebar, modal, toast)
├── storage/       # Mock + localStorage
├── main.js        # Entry point
└── style.css      # Tailwind styles
```

---

## API Architecture

This admin panel communicates with multiple microservices:

- Auth Service
- User Service (customers)
- Product Service
- Cart Service
- Order Service
- Feed Service

---

## Build

```bash
npm run build
npm run preview
```

---

## Notes

This project is part of a full-stack ecommerce system:

- customer frontend
- admin panel (this repo)
- backend microservices


