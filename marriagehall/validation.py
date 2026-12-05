
"""Request validation - mirrors the Bean Validation rules on HallBookingDTO."""

import re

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
        raise BadRequestError(
            f"Invalid {label}. Use the format YYYY-MM-DD."
        )


def validate_booking_payload(data):
    """Validate a JSON body and return a clean dict. Raises BadRequestError."""

    if not isinstance(data, dict):
        raise BadRequestError("Invalid request.")

    # Customer name validation
    customer = data.get("customerName")

    if customer is None or not str(customer).strip():
        raise BadRequestError("Customer name must not be blank.")

    customer = str(customer).strip()

    if len(customer) > 100:
        raise BadRequestError(
            "Customer name must be at most 100 characters."
        )

    # Allow only capital letters, small letters and spaces
    if not re.fullmatch(r"[A-Za-z ]+", customer):
        raise BadRequestError(
            "Customer name must contain only capital letters, "
            "small letters and spaces."
        )

    # Hall name validation
    hall = data.get("hallName")

    if hall is None or not str(hall).strip():
        raise BadRequestError("Hall name must not be blank.")

    if len(str(hall)) > 100:
        raise BadRequestError(
            "Hall name must be at most 100 characters."
        )

    # Event date validation
    if data.get("eventDate") in (None, ""):
        raise BadRequestError("Event date is required.")

    event_date = parse_date(data.get("eventDate"), "event date")

    if not event_date > date.today():
        raise BadRequestError("Event date must be in the future")

    # Hall capacity validation
    capacity = data.get("hallCapacity")

    if capacity is None:
        raise BadRequestError("Hall capacity is required.")

    try:
        capacity = int(capacity)
    except (ValueError, TypeError):
        raise BadRequestError("Hall capacity must be a number.")

    if capacity < 51:
        raise BadRequestError(
            "Hall capacity must be greater than 50"
        )

    # Rent amount validation
    rent = data.get("rentAmount")

    if rent is None:
        raise BadRequestError("Rent amount is required.")

    try:
        rent = Decimal(str(rent))
    except (InvalidOperation, ValueError):
        raise BadRequestError("Rent amount must be a number.")

    if rent < Decimal("0.01"):
        raise BadRequestError("Rent must be greater than zero")

    # Booking status validation
    status = data.get("bookingStatus")

    if status is None or not str(status).strip():
        raise BadRequestError("Booking status must not be blank.")

    if str(status).upper() not in VALID_STATUSES:
        raise BadRequestError(
            "Status must be CONFIRMED, PENDING or CANCELLED"
        )

    # Return validated booking details
    return {
        "customerName": customer,
        "hallName": str(hall),
        "eventDate": event_date,
        "hallCapacity": capacity,
        "rentAmount": rent,
        "bookingStatus": str(status),
    }
