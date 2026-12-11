\# Event Ticket Booking System



A full-stack web application that allows users to discover events, book tickets, manage bookings, and cancel bookings. Administrators can create, update, and delete events.



\## Tech Stack



\### Backend

\- Python

\- FastAPI

\- SQLAlchemy

\- SQLite

\- JWT Authentication

\- Pytest



\### Frontend

\- React

\- Vite

\- JavaScript

\- Tailwind CSS



\## Features



\### User Features

\- User registration and login

\- JWT-based authentication

\- Browse upcoming events

\- Search and filter events

\- Book multiple tickets

\- View personal bookings

\- Cancel bookings before an event starts



\### Admin Features

\- Admin authentication

\- Create events

\- Update events

\- Delete events

\- Manage event seat availability



\### Booking Rules

\- Users cannot book tickets for events that have already started.

\- Ticket quantity must be at least one.

\- Users cannot book more tickets than the available seats.

\- Booking records store the ticket price at booking time.

\- Only the booking owner can cancel their booking.

\- A booking cannot be cancelled more than once.

\- Cancelled bookings restore the available seats.



\## Project Structure



```text

event-ticket-booking-system/

├── backend/

│   ├── app/

│   │   ├── models/

│   │   ├── routes/

│   │   ├── schemas/

│   │   ├── services/

│   │   ├── main.py

│   │   └── create\_admin.py

│   ├── tests/

│   ├── .env.example

│   └── requirements.txt

├── frontend/

│   ├── src/

│   ├── index.html

│   └── package.json

├── prompts/

├── screenshots/

├── .gitignore

└── README.md

