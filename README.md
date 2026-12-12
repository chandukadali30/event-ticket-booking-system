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
|-- backend/
|   |-- app/
|   |   |-- models/
|   |   |-- routes/
|   |   |-- schemas/
|   |   |-- services/
|   |   |-- main.py
|   |   |-- create_admin.py
|   |-- tests/
|   |-- .env.example
|   |-- requirements.txt
|-- frontend/
|   |-- src/
|   |-- index.html
|   |-- package.json
|-- prompts/
|-- screenshots/
|-- .gitignore
|-- README.md
```

## Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/chandukadali30/event-ticket-booking-system.git
cd event-ticket-booking-system
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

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

http://127.0.0.1:8000/docs

### 3. Frontend Setup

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
For detailed AI usage documentation and ChatGPT conversation history, see [AI Usage Documentation](prompts/AI_USAGE.md).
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
