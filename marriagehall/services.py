"""Business logic - same rules as MarriageHallServiceImpl.java."""
from datetime import date
from decimal import Decimal

from sqlalchemy import func

import config
from .errors import BadRequestError, NotFoundError
from .models import MarriageHallBooking, db
from .validation import VALID_STATUSES


def _find(booking_id):
    booking = db.session.get(MarriageHallBooking, booking_id)
    if booking is None:
        raise NotFoundError(f"Booking {booking_id} was not found.")
    return booking


def _validate_and_set_hall_details(dto, current_id=None):
    if dto["eventDate"] <= date.today():
        raise BadRequestError("Event date must be in the future.")

    info = config.HALL_CATALOG.get(dto["hallName"])
    if info is None:
        raise BadRequestError("Please select a hall from the available hall list.")
    if info["capacity"] <= 50:
        raise BadRequestError("Hall capacity must be greater than 50.")

    query = MarriageHallBooking.query.filter(
        func.lower(MarriageHallBooking.hall_name) == dto["hallName"].lower(),
        MarriageHallBooking.event_date == dto["eventDate"],
        func.lower(MarriageHallBooking.booking_status) != "cancelled",
    )
    if current_id is not None:
        query = query.filter(MarriageHallBooking.booking_id != current_id)
    if query.first() is not None:
        raise BadRequestError(
            "This hall is already booked for the selected date. Please choose another date or hall."
        )

    # capacity and rent always come from the hall catalog, never from the client
    dto["hallCapacity"] = info["capacity"]
    dto["rentAmount"] = Decimal(str(info["rentAmount"]))

    status = dto["bookingStatus"].upper()
    if status not in VALID_STATUSES:
        raise BadRequestError("Choose CONFIRMED, PENDING or CANCELLED status.")
    dto["bookingStatus"] = status


def _copy(dto, entity):
    entity.customer_name = dto["customerName"].strip()
    entity.hall_name = dto["hallName"]
    entity.event_date = dto["eventDate"]
    entity.hall_capacity = dto["hallCapacity"]
    entity.rent_amount = dto["rentAmount"]
    entity.booking_status = dto["bookingStatus"]


def create(dto):
    _validate_and_set_hall_details(dto, None)
    entity = MarriageHallBooking()
    _copy(dto, entity)
    db.session.add(entity)
    db.session.commit()
    return entity.to_dict()


def get_all():
    return [b.to_dict() for b in MarriageHallBooking.query.order_by(MarriageHallBooking.booking_id).all()]


def get_by_id(booking_id):
    return _find(booking_id).to_dict()


def update(booking_id, dto):
    entity = _find(booking_id)
    _validate_and_set_hall_details(dto, booking_id)
    _copy(dto, entity)
    db.session.commit()
    return entity.to_dict()


def delete(booking_id):
    entity = _find(booking_id)
    db.session.delete(entity)
    db.session.commit()


def by_dates(start, end):
    if start is None or end is None or end < start:
        raise BadRequestError("Please provide a valid start and end date.")
    rows = (
        MarriageHallBooking.query
        .filter(MarriageHallBooking.event_date.between(start, end))
        .order_by(MarriageHallBooking.booking_id).all()
    )
    return [b.to_dict() for b in rows]


def by_capacity(capacity):
    if capacity is None or capacity <= 50:
        raise BadRequestError("Minimum capacity must be greater than 50.")
    rows = (
        MarriageHallBooking.query
        .filter(MarriageHallBooking.hall_capacity >= capacity)
        .order_by(MarriageHallBooking.booking_id).all()
    )
    return [b.to_dict() for b in rows]


def by_status(status):
    rows = (
        MarriageHallBooking.query
        .filter(func.lower(MarriageHallBooking.booking_status) == status.lower())
        .order_by(MarriageHallBooking.booking_id).all()
    )
    return [b.to_dict() for b in rows]


def halls():
    return {name: {"capacity": i["capacity"], "rentAmount": i["rentAmount"]}
            for name, i in config.HALL_CATALOG.items()}
