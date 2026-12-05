"""REST API under /api/v1/hall-bookings - same endpoints as MarriageHallController.java."""
from flask import Blueprint, jsonify, request

from . import services
from .errors import BadRequestError
from .validation import parse_date, validate_booking_payload

api = Blueprint("api", __name__, url_prefix="/api/v1/hall-bookings")


def _json_body():
    data = request.get_json(silent=True)
    if data is None:
        raise BadRequestError("Invalid or missing JSON request body.")
    return data


@api.post("")
def add():
    dto = validate_booking_payload(_json_body())
    return jsonify(services.create(dto)), 201


@api.get("")
def display():
    return jsonify(services.get_all())


@api.get("/halls")
def halls():
    return jsonify(services.halls())


@api.get("/reports/dates")
def report_dates():
    start, end = request.args.get("start"), request.args.get("end")
    if not start or not end:
        raise BadRequestError("Please provide a valid start and end date.")
    return jsonify(services.by_dates(parse_date(start, "start date"), parse_date(end, "end date")))


@api.get("/reports/capacity")
def report_capacity():
    raw = request.args.get("minCapacity")
    try:
        capacity = int(raw)
    except (TypeError, ValueError):
        raise BadRequestError("Minimum capacity must be greater than 50.")
    return jsonify(services.by_capacity(capacity))


@api.get("/reports/status")
def report_status():
    status = request.args.get("status")
    if not status:
        raise BadRequestError("Status is required.")
    return jsonify(services.by_status(status))


@api.get("/<int:booking_id>")
def get_one(booking_id):
    return jsonify(services.get_by_id(booking_id))


@api.put("/<int:booking_id>")
def update(booking_id):
    dto = validate_booking_payload(_json_body())
    return jsonify(services.update(booking_id, dto))


@api.delete("/<int:booking_id>")
def delete(booking_id):
    services.delete(booking_id)
    return "", 204
