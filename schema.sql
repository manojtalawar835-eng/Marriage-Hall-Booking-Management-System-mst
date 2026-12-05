CREATE DATABASE IF NOT EXISTS marriage_hall_db;
USE marriage_hall_db;

CREATE TABLE IF NOT EXISTS MarriageHallBookings (
  BookingID INT PRIMARY KEY AUTO_INCREMENT,
  CustomerName VARCHAR(100) NOT NULL,
  HallName VARCHAR(100) NOT NULL,
  EventDate DATE NOT NULL,
  HallCapacity INT NOT NULL,
  RentAmount DECIMAL(10,2) NOT NULL,
  BookingStatus VARCHAR(20) NOT NULL
);
