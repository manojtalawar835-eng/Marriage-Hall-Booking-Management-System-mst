"""
Configuration for the Marriage Hall Booking Management System (Python / Flask).

Same settings as the original Spring Boot application.properties:
  - server port 8080
  - MySQL database "marriage_hall_db" (created automatically if missing)
"""

# ---------------------------------------------------------------------------
# DATABASE  ->  change MYSQL_PASSWORD to your real MySQL root password
# ---------------------------------------------------------------------------
USE_MYSQL = True            # set to False to use a local SQLite file instead (no MySQL needed)

MYSQL_HOST = "localhost"
MYSQL_PORT = 3306
MYSQL_USER = "root"
MYSQL_PASSWORD = "password"
MYSQL_DATABASE = "marriage_hall_db"

SQLITE_FILE = "marriage_hall.db"   # used only when USE_MYSQL = False

# ---------------------------------------------------------------------------
# SERVER
# ---------------------------------------------------------------------------
SERVER_PORT = 8080
SHOW_SQL = True             # print SQL statements in the console (like spring.jpa.show-sql=true)

# ---------------------------------------------------------------------------
# SAMPLE HALLS  (name -> capacity, rent).  Edit here to change halls/prices.
# ---------------------------------------------------------------------------
HALL_CATALOG = {
    "Royal Palace Convention Hall": {"capacity": 500, "rentAmount": 85000.00},
    "Grand Lotus Wedding Hall":     {"capacity": 350, "rentAmount": 65000.00},
    "Maharaja Banquet Hall":        {"capacity": 250, "rentAmount": 50000.00},
    "Green Garden Function Hall":   {"capacity": 180, "rentAmount": 35000.00},
    "Sree Lakshmi Kalyana Mantapa": {"capacity": 120, "rentAmount": 25000.00},
}
