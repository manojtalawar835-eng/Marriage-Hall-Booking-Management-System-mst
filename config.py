"""
Configuration for the Marriage Hall Booking Management System (Python / Flask).

Same settings as the original Spring Boot application.properties:
  - server port 8080
  - MySQL database "marriage_hall_db" (created automatically if missing)
"""

# ---------------------------------------------------------------------------
# DATABASE  ->  change MYSQL_PASSWORD to your real MySQL root password
# ---------------------------------------------------------------------------

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def env_bool(name, default=False):
    return os.getenv(name, str(default)).strip().lower() in (
        "true", "1", "yes", "on"
    )


# DATABASE
USE_MYSQL = env_bool("USE_MYSQL", True)

MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "password")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "marriage_hall_db")

# Enable TLS automatically for remote database connections.
MYSQL_USE_SSL = env_bool(
    "MYSQL_USE_SSL",
    MYSQL_HOST not in ("localhost", "127.0.0.1")
)

MYSQL_SSL_CA = os.path.abspath(
    os.getenv(
        "MYSQL_SSL_CA",
        os.path.join(BASE_DIR, "isrgrootx1.pem")
    )
)

SQLITE_FILE = "marriage_hall.db"

# SERVER
SERVER_PORT = int(os.getenv("SERVER_PORT", "8080"))
SHOW_SQL = env_bool("SHOW_SQL", False)

# DEFAULT HALLS
HALL_CATALOG = {
    "Royal Palace Convention Hall": {
        "capacity": 500,
        "rentAmount": 85000.00
    },
    "Grand Lotus Wedding Hall": {
        "capacity": 350,
        "rentAmount": 65000.00
    },
    "Maharaja Banquet Hall": {
        "capacity": 250,
        "rentAmount": 50000.00
    },
    "Green Garden Function Hall": {
        "capacity": 180,
        "rentAmount": 35000.00
    },
    "Sree Lakshmi Kalyana Mantapa": {
        "capacity": 120,
        "rentAmount": 25000.00
    }
}
