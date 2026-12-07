
USE ecommerce_db;

CREATE TABLE products (
    id INT PRIMARY KEY,
    title VARCHAR(255),
    category VARCHAR(100),
    price DECIMAL(10,2),
    stock INT,
    brand VARCHAR(150),
    rating DECIMAL(5,2)
);

CREATE TABLE users (
    id INT PRIMARY KEY,
    firstName VARCHAR(100),
    lastName VARCHAR(100),
    email VARCHAR(255),
    gender VARCHAR(30),
    age INT,
    phone VARCHAR(50)
);

CREATE TABLE carts (
    id INT PRIMARY KEY,
    userId INT,
    total DECIMAL(12,2),
    discountedTotal DECIMAL(12,2),
    totalProducts INT,
    totalQuantity INT
);
