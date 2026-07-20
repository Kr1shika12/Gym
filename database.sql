CREATE DATABASE IF NOT EXISTS gym_membership_management;
USE gym_membership_management;

CREATE TABLE members (
    member_id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    contact VARCHAR(20),
    membership_start_date DATE,
    membership_end_date DATE
);

CREATE TABLE trainers (
    trainer_id INT PRIMARY KEY,
    name VARCHAR(100),
    expertise VARCHAR(100),
    availability VARCHAR(100)
);

CREATE TABLE sessions (
    session_id INT PRIMARY KEY,
    member_id INT,
    trainer_id INT,
    session_date DATE,
    session_time TIME,
    duration INT,
    training_type VARCHAR(100),

    FOREIGN KEY (member_id) REFERENCES members(member_id),
    FOREIGN KEY (trainer_id) REFERENCES trainers(trainer_id)
);
