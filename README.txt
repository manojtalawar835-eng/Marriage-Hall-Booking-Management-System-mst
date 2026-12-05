MARRIAGE HALL BOOKING MANAGEMENT SYSTEM - PYTHON (FLASK) VERSION

Same UI/UX, same pages, same REST API, same rules and same MySQL database as the
original Spring Boot project. Only the backend is rewritten in Python.

REQUIREMENTS
1. Python 3.9 or later
2. MySQL Server 8.x   (or set USE_MYSQL = False in config.py to use SQLite instead)
3. Internet connection for pip packages and the Bootstrap CDN

HOW TO RUN (Windows)
1. Extract the zip.
2. Open config.py and change MYSQL_PASSWORD = "YOUR_MYSQL_PASSWORD" to your real
   MySQL root password (change MYSQL_USER too if it is not root).
3. Start MySQL Server.
4. Double-click run.bat
   (or in a terminal:  python -m venv venv  ->  venv\Scripts\activate
    ->  pip install -r requirements.txt  ->  python app.py)
5. Open http://localhost:8080 in your browser.

HOW TO RUN (Linux / macOS)
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python app.py

PAGES
Page 1: http://localhost:8080/              (home page with VIVAHA logo and wedding hall illustration)
Page 2: http://localhost:8080/booking.html  (booking management dashboard)

FEATURES (unchanged)
- Add, view, edit, cancel and permanently delete bookings.
- Confirmation popup before cancel and delete.
- Cancel changes status to CANCELLED and keeps the record.
- Delete permanently removes the record after confirmation.
- Five sample halls with fixed rent and capacity (auto-filled when a hall is selected).
- All halls have capacity above 50.
- Event date must be in the future.
- Same hall cannot be booked twice for the same date unless the earlier booking is CANCELLED.
- Reports by date range, minimum capacity and status.
- REST API under /api/v1/hall-bookings

REST API
POST   /api/v1/hall-bookings                    create
GET    /api/v1/hall-bookings                    list all
GET    /api/v1/hall-bookings/{id}               get one
PUT    /api/v1/hall-bookings/{id}               update
DELETE /api/v1/hall-bookings/{id}               delete
GET    /api/v1/hall-bookings/reports/dates?start=YYYY-MM-DD&end=YYYY-MM-DD
GET    /api/v1/hall-bookings/reports/capacity?minCapacity=51
GET    /api/v1/hall-bookings/reports/status?status=CONFIRMED
GET    /api/v1/hall-bookings/halls

SAMPLE HALLS AND PRICES
Royal Palace Convention Hall - capacity 500 - Rs. 85,000
Grand Lotus Wedding Hall     - capacity 350 - Rs. 65,000
Maharaja Banquet Hall        - capacity 250 - Rs. 50,000
Green Garden Function Hall   - capacity 180 - Rs. 35,000
Sree Lakshmi Kalyana Mantapa - capacity 120 - Rs. 25,000
(Edit HALL_CATALOG in config.py to change them.)

DATABASE
Database: marriage_hall_db (created automatically if it does not exist)
Table:    MarriageHallBookings (created automatically on startup).
A matching manual schema is included in schema.sql.

PROJECT STRUCTURE
app.py                     entry point (python app.py)
config.py                  database settings, port, hall catalog
requirements.txt           Python packages
run.bat                    one-click start for Windows
schema.sql                 manual MySQL schema
marriagehall/
    __init__.py            app factory (DB setup, static pages)
    models.py              MarriageHallBooking table  (= entity)
    validation.py          request validation        (= DTO rules)
    services.py            business logic            (= service layer)
    routes.py              REST endpoints            (= controller)
    errors.py              JSON error handling       (= exception handler)
static/                    index.html, booking.html, app.js, style.css, wedding-hall.svg (identical to original)

IMPORTANT
- Rent and capacity are assigned by the backend from the selected hall, not typed by the user.
- This is a local mini-project demo; no authentication or real payment processing.
