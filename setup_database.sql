-- Portfolio Chatbot Database Setup
-- Run this script in your MySQL database to set up the required tables

-- Create database if it doesn't exist
CREATE DATABASE IF NOT EXISTS portfolio_chatbot;
USE portfolio_chatbot;

-- Create chat_history table
CREATE TABLE IF NOT EXISTS chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    session_id VARCHAR(255) NOT NULL,
    user_message TEXT NOT NULL,
    bot_response TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_session_id (session_id),
    INDEX idx_timestamp (timestamp)
);

-- Create portfolio_content table for storing extracted content
CREATE TABLE IF NOT EXISTS portfolio_content (
    id INT AUTO_INCREMENT PRIMARY KEY,
    content_type VARCHAR(50) NOT NULL,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    embedding JSON,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_content_type (content_type),
    INDEX idx_title (title)
);

-- Insert sample data (optional - the app will extract from HTML)
INSERT INTO portfolio_content (content_type, title, content) VALUES
('about', 'About Me', 'I am a motivated Computer Science Graduate with a solid foundation in software development and full-stack programming. Proficient in C/C++, C#, Java, JavaScript, Python, Angular and React Native, with strong skills in object-oriented design, data structures, algorithms, and database management.'),
('skills', 'Technical Skills', 'C/C++, C#, Java, JavaScript, Python, Angular, React, React Native, Spring Boot, Flask, MySQL, SQL Server, Git, Jira, CI/CD'),
('experience', 'Professional Experience', 'Software Engineer at Softronic Systems - Developing web applications using Angular, C# (.NET) and MySQL. Implementing backend APIs, database design, and front-end integration.'),
('education', 'Education', 'BS Computer Science from Muhammad Ali Jinnah University (2021-2025)'),
('projects', 'Key Projects', 'DesktopAI 3.2 (FYP), Airline Reservation System (C++), Ecommerce Store (React Native), Event Management System (Spring Boot), Facial Recognition System (Freelance), Criminal Record & Detection (Freelance)');

-- Show tables to verify setup
SHOW TABLES;
