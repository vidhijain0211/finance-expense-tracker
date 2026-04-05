CREATE DATABASE finance_db;

USE finance_db;

CREATE TABLE user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    role VARCHAR(50),
    status VARCHAR(50) DEFAULT 'active'
);

CREATE TABLE record (
    id INT PRIMARY KEY AUTO_INCREMENT,
    amount FLOAT,
    category VARCHAR(100),
    description VARCHAR(255),
    type VARCHAR(50),
    date DATE,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES user(id)
);