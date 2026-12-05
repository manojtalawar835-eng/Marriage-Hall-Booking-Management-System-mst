"""Request validation - mirrors the Bean Validation rules on HallBookingDTO."""
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from .errors import BadRequestError

VALID_STATUSES = ("CONFIRMED", "PENDING", "CANCELLED")


def parse_date(value, label="date"):
    if isinstance(value, date):
        return value
    try:
        return datetime.strptime(str(value), "%Y-%m-%d").date()
    except (ValueError, TypeError):
        raise BadRequestError(f"Invalid {label}. Use the format YYYY-MM-DD.")


def validate_booking_payload(data):
    """Validate a JSON body and return a clean dict. Raises BadRequestError."""
    if not isinstance(data, dict):
        raise BadRequestError("Invalid request.")

    customer = data.get("customerName")
    if customer is None or not str(customer).strip():
        raise BadRequestError("Customer name must not be blank.")
    if len(str(customer)) > 100:
        raise BadRequestError("Customer name must be at most 100 characters.")

    hall = data.get("hallName")
    if hall is None or not str(hall).strip():
        raise BadRequestError("Hall name must not be blank.")
    if len(str(hall)) > 100:
        raise BadRequestError("Hall name must be at most 100 characters.")

    if data.get("eventDate") in (None, ""):
        raise BadRequestError("Event date is required.")
    event_date = parse_date(data.get("eventDate"), "event date")
    if not event_date > date.today():
        raise BadRequestError("Event date must be in the future")

    capacity = data.get("hallCapacity")
    if capacity is None:
        raise BadRequestError("Hall capacity is required.")
    try:
        capacity = int(capacity)
    except (ValueError, TypeError):
        raise BadRequestError("Hall capacity must be a number.")
    if capacity < 51:
        raise BadRequestError("Hall capacity must be greater than 50")

    rent = data.get("rentAmount")
    if rent is None:
        raise BadRequestError("Rent amount is required.")
    try:
        rent = Decimal(str(rent))
    except (InvalidOperation, ValueError):
        raise BadRequestError("Rent amount must be a number.")
    if rent < Decimal("0.01"):
        raise BadRequestError("Rent must be greater than zero")

    status = data.get("bookingStatus")
    if status is None or not str(status).strip():
        raise BadRequestError("Booking status must not be blank.")
    if str(status).upper() not in VALID_STATUSES:
        raise BadRequestError("Status must be CONFIRMED, PENDING or CANCELLED")

    return {
        "customerName": str(customer),
        "hallName": str(hall),
        "eventDate": event_date,
        "hallCapacity": capacity,
        "rentAmount": rent,
        "bookingStatus": str(status),
    }
