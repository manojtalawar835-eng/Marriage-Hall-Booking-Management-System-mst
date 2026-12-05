from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class MarriageHallBooking(db.Model):
    __tablename__ = "MarriageHallBookings"

    booking_id = db.Column("BookingID", db.Integer, primary_key=True, autoincrement=True)
    customer_name = db.Column("CustomerName", db.String(100), nullable=False)
    hall_name = db.Column("HallName", db.String(100), nullable=False)
    event_date = db.Column("EventDate", db.Date, nullable=False)
    hall_capacity = db.Column("HallCapacity", db.Integer, nullable=False)
    rent_amount = db.Column("RentAmount", db.Numeric(10, 2), nullable=False)
    booking_status = db.Column("BookingStatus", db.String(20), nullable=False)

    def to_dict(self):
        """Same JSON shape as HallBookingDTO."""
        return {
            "bookingId": self.booking_id,
            "customerName": self.customer_name,
            "hallName": self.hall_name,
            "eventDate": self.event_date.isoformat(),
            "hallCapacity": self.hall_capacity,
            "rentAmount": float(self.rent_amount),
            "bookingStatus": self.booking_status,
        }
