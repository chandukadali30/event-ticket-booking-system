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
## My AI Usage

### AI Tool Used
- ChatGPT (OpenAI)

### How I Used AI
- Used ChatGPT to understand the assessment requirements and plan the application structure.
- Took guidance for developing the FastAPI backend and React frontend.
- Used AI assistance to write initial implementation code and test cases.
- Used ChatGPT to understand errors, debug issues, and improve the application.
- Asked for explanations of authentication, database models, event management, ticket booking, and cancellation logic.

### My Reflection
ChatGPT helped me learn concepts and complete development tasks more efficiently. I followed the implementation steps, ran the application, tested API endpoints, and verified the main booking and cancellation workflows. This experience helped me understand how to use AI responsibly as a development assistant.
