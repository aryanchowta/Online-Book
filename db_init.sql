-- Create database and tables for online_book
CREATE DATABASE IF NOT EXISTS online_book CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE online_book;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  email VARCHAR(255) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  is_admin BOOL DEFAULT FALSE,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS books (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  author VARCHAR(255),
  description TEXT,
  image_path VARCHAR(255) DEFAULT  NULL, 
  price DECIMAL(8,2) NOT NULL DEFAULT 0.00,
  file_path VARCHAR(1024),
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS purchases (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  book_id INT NOT NULL,
  price DECIMAL(8,2) NOT NULL,
  purchased_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (book_id) REFERENCES books(id)
);

-- Sample data
INSERT INTO books (title, author, description, image_path, price, file_path) VALUES
('The Example Book', 'Alice Author', 'An example eBook used for testing and demo.', null, 9.99, 'sample_files/example_book.pdf');
