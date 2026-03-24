-- 1. Create Database
CREATE DATABASE IF NOT EXISTS login_system;

-- 2. Use the Database
USE login_system;

-- 3. Create Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. Insert Sample Data
INSERT INTO users (username, email, password) VALUES
('john_doe', 'john@example.com', 'john123'),  -- sample password (plain for now, will hash in Python)
('jane_smith', 'jane@example.com', 'jane123'),
('alex_king', 'alex@example.com', 'alex123');
