# Event Ticket Booking System

A full-stack web application that allows users to discover events, book tickets, manage bookings, and cancel bookings. Administrators can create, update, delete events, and manage seat availability.

## Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Pytest

### Frontend
- React
- Vite
- JavaScript
- Tailwind CSS

## Features

### User Features
- User registration and login
- JWT-based authentication
- Browse upcoming events
- Search and filter events
- Book multiple tickets
- View personal bookings
- Cancel bookings before an event starts

### Admin Features
- Admin authentication
- Create events
- Update events
- Delete events
- Add seats to existing events
- Manage event seat availability

### Booking Rules
- Users cannot book tickets for events that have already started.
- Ticket quantity must be at least one.
- Users cannot book more tickets than the available seats.
- Booking records store the ticket price at booking time.
- Only the booking owner can cancel their booking.
- A booking cannot be cancelled more than once.
- Cancelled bookings restore the available seats.

## Project Structure

```text
event-ticket-booking-system/
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ app/
â”‚   â”‚   â”œâ”€â”€ models/
â”‚   â”‚   â”œâ”€â”€ routes/
â”‚   â”‚   â”œâ”€â”€ schemas/
â”‚   â”‚   â”œâ”€â”€ services/
â”‚   â”‚   â”œâ”€â”€ main.py
â”‚   â”‚   â””â”€â”€ create_admin.py
â”‚   â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ .env.example
â”‚   â””â”€â”€ requirements.txt
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ index.html
â”‚   â””â”€â”€ package.json
â”œâ”€â”€ prompts/
â”œâ”€â”€ screenshots/
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/chandukadali30/event-ticket-booking-system.git
cd event-ticket-booking-system
```

### 2. Backend setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Configure the environment variables using `.env.example` as a reference.

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend API documentation:

`http://127.0.0.1:8000/docs`

### 3. Frontend setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite.

## Screenshots

### Events Page

![Events Page](screenshots/events-page.png)

### My Bookings

![My Bookings](screenshots/my-bookings.png)

### Admin Dashboard

![Admin Dashboard](screenshots/admin-dashboard.png)

## Test Report

Backend tests were executed using Pytest.

```text
28 passed
3 warnings
```

Frontend production build completed successfully using:

```bash
npm run build
```

## My AI Usage

### AI Tool Used
- ChatGPT (OpenAI)

### How I Used AI
- Used ChatGPT to understand the assessment requirements and plan the application structure.
- Took guidance for developing the FastAPI backend and React frontend.
- Used AI assistance to understand implementation approaches and test cases.
- Used ChatGPT to understand errors, debug issues, and improve the application.
- Asked for explanations of authentication, database models, event management, ticket booking, and cancellation logic.

### My Reflection

ChatGPT helped me learn concepts and complete development tasks more efficiently. I followed the implementation steps, ran the application, tested API endpoints, and verified the main booking and cancellation workflows. This experience helped me understand how to use AI responsibly as a development assistant.

Complete, unedited AI conversation histories are maintained separately in the `prompts/` directory.
