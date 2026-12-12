
import { useEffect, useState } from "react";
import { apiRequest } from "./api";

const emptyEventForm = {
  event_code: "",
  name: "",
  description: "",
  venue: "",
  category: "",
  event_date: "",
  ticket_price: "",
  total_seats: "",
};

function toLocalDateTime(value) {
  const date = new Date(value);
  const offset = date.getTimezoneOffset();

  return new Date(date.getTime() - offset * 60000)
    .toISOString()
    .slice(0, 16);
}

function App() {
  const [activeTab, setActiveTab] = useState("events");
  const [events, setEvents] = useState([]);
  const [bookings, setBookings] = useState([]);
  const [token, setToken] = useState(localStorage.getItem("token") || "");
  const [isAdmin, setIsAdmin] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");
  const [ticketCounts, setTicketCounts] = useState({});

  const [loginData, setLoginData] = useState({
    email: "",
    password: "",
  });

  const [registerData, setRegisterData] = useState({
    name: "",
    email: "",
    password: "",
  });

  const [eventForm, setEventForm] = useState(emptyEventForm);
  const [editingEventId, setEditingEventId] = useState(null);

  async function loadEvents() {
    try {
      const data = await apiRequest("/events/");
      setEvents(data);
    } catch (err) {
      setError(err.message);
    }
  }

  async function loadBookings() {
    try {
      const data = await apiRequest("/bookings/my", {
        headers: { Authorization: `Bearer ${token}` },
      });

      setBookings(data);
    } catch (err) {
      setError(err.message);
    }
  }

  async function loadProfile(accessToken = token) {
    try {
      const user = await apiRequest("/auth/me", {
        headers: {
          Authorization: `Bearer ${accessToken}`,
        },
      });

      setIsAdmin(user.is_admin);
    } catch (err) {
      setIsAdmin(false);
    }
  }

  useEffect(() => {
    loadEvents();
  }, []);

  useEffect(() => {
    if (token) {
      loadBookings();
      loadProfile(token);
    } else {
      setIsAdmin(false);
      setBookings([]);
    }
  }, [token]);

  async function handleRegister(e) {
    e.preventDefault();
    setError("");
    setMessage("");

    try {
      await apiRequest("/auth/register", {
        method: "POST",
        body: JSON.stringify(registerData),
      });

      setMessage("Registration successful! Please login.");
      setRegisterData({
        name: "",
        email: "",
        password: "",
      });

      setActiveTab("login");
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleLogin(e) {
    e.preventDefault();
    setError("");
    setMessage("");

    try {
      const data = await apiRequest("/auth/login", {
        method: "POST",
        body: JSON.stringify(loginData),
      });

      localStorage.setItem("token", data.access_token);
      setToken(data.access_token);

      await loadProfile(data.access_token);

      setMessage("Login successful!");
      setActiveTab("events");
    } catch (err) {
      setError(err.message);
    }
  }

  function handleLogout() {
    localStorage.removeItem("token");
    setToken("");
    setBookings([]);
    setIsAdmin(false);
    setMessage("Logged out successfully.");
    setActiveTab("events");
  }

  async function handleBooking(eventId) {
    if (!token) {
      setError("Please login before booking tickets.");
      setActiveTab("login");
      return;
    }

    const tickets = Number(ticketCounts[eventId] || 1);

    setError("");
    setMessage("");

    try {
      await apiRequest("/bookings/", {
        method: "POST",
        headers: { Authorization: `Bearer ${token}` },
        body: JSON.stringify({
          event_id: eventId,
          tickets,
        }),
      });

      setMessage("Tickets booked successfully!");

      await loadEvents();
      await loadBookings();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleCancel(bookingId) {
    setError("");
    setMessage("");

    try {
      await apiRequest(`/bookings/${bookingId}`, {
        method: "DELETE",
        headers: { Authorization: `Bearer ${token}` },
      });

      setMessage("Booking cancelled successfully!");

      await loadBookings();
      await loadEvents();
    } catch (err) {
      setError(err.message);
    }
  }

  function handleEventFormChange(e) {
    const { name, value } = e.target;

    setEventForm((previous) => ({
      ...previous,
      [name]: value,
    }));
  }

  async function handleEventSubmit(e) {
    e.preventDefault();

    setError("");
    setMessage("");

    const eventData = {
      ...eventForm,
      event_date: new Date(eventForm.event_date).toISOString(),
      ticket_price: Number(eventForm.ticket_price),
      total_seats: Number(eventForm.total_seats),
    };

    try {
      await apiRequest(
        editingEventId ? `/events/${editingEventId}` : "/events/",
        {
          method: editingEventId ? "PUT" : "POST",
          headers: { Authorization: `Bearer ${token}` },
          body: JSON.stringify(eventData),
        }
      );

      setMessage(
        editingEventId
          ? "Event updated successfully!"
          : "Event created successfully!"
      );

      setEventForm(emptyEventForm);
      setEditingEventId(null);

      await loadEvents();
    } catch (err) {
      setError(err.message);
    }
  }

  function startEditingEvent(event) {
    setEditingEventId(event.id);

    setEventForm({
      event_code: event.event_code,
      name: event.name,
      description: event.description || "",
      venue: event.venue,
      category: event.category,
      event_date: toLocalDateTime(event.event_date),
      ticket_price: String(event.ticket_price),
      total_seats: String(event.total_seats),
    });

    setError("");
    setMessage("");

    window.scrollTo({
      top: 0,
      behavior: "smooth",
    });
  }

  async function handleDeleteEvent(eventId) {
    const confirmed = window.confirm(
      "Are you sure you want to delete this event?"
    );

    if (!confirmed) return;

    setError("");
    setMessage("");

    try {
      await apiRequest(`/events/${eventId}`, {
        method: "DELETE",
        headers: { Authorization: `Bearer ${token}` },
      });

      setMessage("Event deleted successfully!");

      await loadEvents();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleAddSeats(eventId) {
    const input = window.prompt(
      "How many additional seats do you want to add?"
    );

    if (input === null) return;

    const seats = Number(input);

    if (!Number.isInteger(seats) || seats <= 0) {
      setError("Please enter a valid positive number of seats.");
      return;
    }

    setError("");
    setMessage("");

    try {
      await apiRequest(`/events/${eventId}/add-seats`, {
        method: "POST",
        headers: { Authorization: `Bearer ${token}` },
        body: JSON.stringify({ seats }),
      });

      setMessage(`${seats} seats added successfully!`);

      await loadEvents();
    } catch (err) {
      setError(err.message);
    }
  }

  function cancelEditing() {
    setEditingEventId(null);
    setEventForm(emptyEventForm);
    setError("");
  }

  const filteredEvents = events.filter((event) =>
    `${event.name} ${event.venue} ${event.category}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <header className="border-b border-slate-800 px-6 py-5">
        <div className="max-w-6xl mx-auto flex flex-wrap justify-between items-center gap-4">
          <h1 className="text-2xl font-bold text-indigo-400">
            Event<span className="text-white">Hub</span>
          </h1>

          <nav className="flex flex-wrap items-center gap-3 text-sm">
            <button
              onClick={() => setActiveTab("events")}
              className="px-3 py-2 rounded-lg hover:bg-slate-800"
            >
              Events
            </button>

            {token && (
              <button
                onClick={() => setActiveTab("bookings")}
                className="px-3 py-2 rounded-lg hover:bg-slate-800"
              >
                My Bookings
              </button>
            )}

            {token && isAdmin && (
              <button
                onClick={() => setActiveTab("admin")}
                className="px-3 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500"
              >
                Admin Dashboard
              </button>
            )}

            {!token ? (
              <>
                <button
                  onClick={() => setActiveTab("login")}
                  className="px-3 py-2 rounded-lg hover:bg-slate-800"
                >
                  Login
                </button>

                <button
                  onClick={() => setActiveTab("register")}
                  className="px-3 py-2 rounded-lg hover:bg-slate-800"
                >
                  Register
                </button>
              </>
            ) : (
              <button
                onClick={handleLogout}
                className="px-3 py-2 rounded-lg hover:bg-slate-800"
              >
                Logout
              </button>
            )}
          </nav>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-6 py-12">
        <h2 className="text-4xl font-bold mb-3">
          Discover Amazing Events
        </h2>

        <p className="text-slate-400 mb-8">
          Find events, book tickets, and create unforgettable memories.
        </p>

        {message && (
          <p className="bg-green-900/40 text-green-300 p-3 rounded-lg mb-5">
            {message}
          </p>
        )}

        {error && (
          <p className="bg-red-900/40 text-red-300 p-3 rounded-lg mb-5">
            {error}
          </p>
        )}

        {activeTab === "events" && (
          <>
            <input
              className="w-full md:w-96 bg-slate-900 border border-slate-700 rounded-lg p-3 mb-8"
              placeholder="Search events, venue or category..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />

            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredEvents.map((event) => (
                <div
                  key={event.id}
                  className="bg-slate-900 border border-slate-800 rounded-xl p-6"
                >
                  <span className="text-indigo-400 text-sm">
                    {event.category}
                  </span>

                  <h3 className="text-xl font-bold mt-2 mb-3">
                    {event.name}
                  </h3>

                  <p className="text-slate-400 text-sm mb-2">
                    Venue: {event.venue}
                  </p>

                  <p className="text-slate-400 text-sm mb-2">
                    Date: {new Date(event.event_date).toLocaleString()}
                  </p>

                  <p className="text-slate-400 text-sm mb-2">
                    Available seats: {event.available_seats}
                  </p>

                  <p className="text-xl font-bold text-indigo-400 my-4">
                    ₹{event.ticket_price}
                  </p>

                  <input
                    type="number"
                    min="1"
                    max={event.available_seats}
                    value={ticketCounts[event.id] || 1}
                    onChange={(e) =>
                      setTicketCounts({
                        ...ticketCounts,
                        [event.id]: e.target.value,
                      })
                    }
                    className="w-20 bg-slate-800 rounded-lg p-2 mr-3"
                  />

                  <button
                    onClick={() => handleBooking(event.id)}
                    disabled={event.available_seats < 1}
                    className="bg-indigo-600 hover:bg-indigo-500 disabled:opacity-50 px-5 py-2 rounded-lg"
                  >
                    Book Tickets
                  </button>
                </div>
              ))}
            </div>

            {filteredEvents.length === 0 && (
              <p className="text-slate-400">
                No upcoming events found.
              </p>
            )}
          </>
        )}

        {activeTab === "register" && (
          <form
            onSubmit={handleRegister}
            className="max-w-md bg-slate-900 p-8 rounded-xl space-y-4"
          >
            <h3 className="text-2xl font-bold">Create Account</h3>

            <input
              required
              placeholder="Full Name"
              className="w-full bg-slate-800 p-3 rounded-lg"
              value={registerData.name}
              onChange={(e) =>
                setRegisterData({
                  ...registerData,
                  name: e.target.value,
                })
              }
            />

            <input
              required
              type="email"
              placeholder="Email"
              className="w-full bg-slate-800 p-3 rounded-lg"
              value={registerData.email}
              onChange={(e) =>
                setRegisterData({
                  ...registerData,
                  email: e.target.value,
                })
              }
            />

            <input
              required
              type="password"
              minLength="8"
              placeholder="Password (minimum 8 characters)"
              className="w-full bg-slate-800 p-3 rounded-lg"
              value={registerData.password}
              onChange={(e) =>
                setRegisterData({
                  ...registerData,
                  password: e.target.value,
                })
              }
            />

            <button className="w-full bg-indigo-600 hover:bg-indigo-500 p-3 rounded-lg">
              Register
            </button>
          </form>
        )}

        {activeTab === "login" && (
          <form
            onSubmit={handleLogin}
            className="max-w-md bg-slate-900 p-8 rounded-xl space-y-4"
          >
            <h3 className="text-2xl font-bold">Login</h3>

            <input
              required
              type="email"
              placeholder="Email"
              className="w-full bg-slate-800 p-3 rounded-lg"
              value={loginData.email}
              onChange={(e) =>
                setLoginData({
                  ...loginData,
                  email: e.target.value,
                })
              }
            />

            <input
              required
              type="password"
              placeholder="Password"
              className="w-full bg-slate-800 p-3 rounded-lg"
              value={loginData.password}
              onChange={(e) =>
                setLoginData({
                  ...loginData,
                  password: e.target.value,
                })
              }
            />

            <button className="w-full bg-indigo-600 hover:bg-indigo-500 p-3 rounded-lg">
              Login
            </button>
          </form>
        )}

        {activeTab === "bookings" && (
          <section>
            <h3 className="text-2xl font-bold mb-6">My Bookings</h3>

            <div className="space-y-4">
              {bookings.map((booking) => (
                <div
                  key={booking.id}
                  className="bg-slate-900 border border-slate-800 rounded-xl p-5 flex flex-wrap justify-between items-center gap-4"
                >
                  <div>
                    <p className="font-bold">Booking #{booking.id}</p>

                    <p className="text-slate-400 text-sm">
                      Event ID: {booking.event_id}
                    </p>

                    <p className="text-slate-400 text-sm">
                      Tickets: {booking.tickets}
                    </p>

                    <p className="text-slate-400 text-sm">
                      Total: ₹
                      {booking.price_at_booking * booking.tickets}
                    </p>

                    <p className="text-sm mt-1">
                      Status: {booking.status}
                    </p>
                  </div>

                  {booking.status === "confirmed" && (
                    <button
                      onClick={() => handleCancel(booking.id)}
                      className="bg-red-600 hover:bg-red-500 px-4 py-2 rounded-lg"
                    >
                      Cancel Booking
                    </button>
                  )}
                </div>
              ))}

              {bookings.length === 0 && (
                <p className="text-slate-400">
                  You have no bookings yet.
                </p>
              )}
            </div>
          </section>
        )}

        {activeTab === "admin" && isAdmin && (
          <section>
            <h3 className="text-2xl font-bold mb-6">
              Admin Dashboard
            </h3>

            <form
              onSubmit={handleEventSubmit}
              className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4 mb-10"
            >
              <h4 className="text-xl font-semibold">
                {editingEventId ? "Update Event" : "Create New Event"}
              </h4>

              <div className="grid md:grid-cols-2 gap-4">
                <input
                  required
                  name="event_code"
                  placeholder="Event Code"
                  value={eventForm.event_code}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />

                <input
                  required
                  name="name"
                  placeholder="Event Name"
                  value={eventForm.name}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />

                <input
                  required
                  name="venue"
                  placeholder="Venue"
                  value={eventForm.venue}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />

                <input
                  required
                  name="category"
                  placeholder="Category"
                  value={eventForm.category}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />

                <input
                  required
                  type="datetime-local"
                  name="event_date"
                  value={eventForm.event_date}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />

                <input
                  required
                  type="number"
                  min="0"
                  step="0.01"
                  name="ticket_price"
                  placeholder="Ticket Price"
                  value={eventForm.ticket_price}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />

                <input
                  required
                  type="number"
                  min="1"
                  name="total_seats"
                  placeholder="Total Seats"
                  value={eventForm.total_seats}
                  onChange={handleEventFormChange}
                  className="bg-slate-800 p-3 rounded-lg"
                />
              </div>

              <textarea
                name="description"
                placeholder="Event Description"
                value={eventForm.description}
                onChange={handleEventFormChange}
                className="w-full bg-slate-800 p-3 rounded-lg"
                rows="3"
              />

              <div className="flex flex-wrap gap-3">
                <button
                  type="submit"
                  className="bg-indigo-600 hover:bg-indigo-500 px-5 py-3 rounded-lg"
                >
                  {editingEventId ? "Update Event" : "Create Event"}
                </button>

                {editingEventId && (
                  <button
                    type="button"
                    onClick={cancelEditing}
                    className="bg-slate-700 hover:bg-slate-600 px-5 py-3 rounded-lg"
                  >
                    Cancel Edit
                  </button>
                )}
              </div>
            </form>

            <h4 className="text-xl font-semibold mb-4">
              Manage Events
            </h4>

            <div className="space-y-4">
              {events.map((event) => (
                <div
                  key={event.id}
                  className="bg-slate-900 border border-slate-800 rounded-xl p-5 flex flex-wrap justify-between items-center gap-4"
                >
                  <div>
                    <p className="font-bold">{event.name}</p>

                    <p className="text-slate-400 text-sm">
                      {event.event_code} · {event.venue}
                    </p>

                    <p className="text-slate-400 text-sm">
                      Available seats: {event.available_seats}
                    </p>
                  </div>

                  <div className="flex flex-wrap gap-3">
                    <button
                      type="button"
                      onClick={() => startEditingEvent(event)}
                      className="bg-amber-600 hover:bg-amber-500 px-4 py-2 rounded-lg"
                    >
                      Edit
                    </button>

                    <button
                      type="button"
                      onClick={() => handleAddSeats(event.id)}
                      className="bg-green-600 hover:bg-green-500 px-4 py-2 rounded-lg"
                    >
                      Add Seats
                    </button>

                    <button
                      type="button"
                      onClick={() => handleDeleteEvent(event.id)}
                      className="bg-red-600 hover:bg-red-500 px-4 py-2 rounded-lg"
                    >
                      Delete
                    </button>
                  </div>
                </div>
              ))}

              {events.length === 0 && (
                <p className="text-slate-400">
                  No events to manage yet.
                </p>
              )}
            </div>
          </section>
        )}

        {activeTab === "admin" && !isAdmin && (
          <p className="text-red-300">
            You do not have permission to access the Admin Dashboard.
          </p>
        )}
      </main>
    </div>
  );
}

export default App;
