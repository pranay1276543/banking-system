CREATE DATABASE banking_db;
USE banking_db;

-- USERS
CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ACCOUNTS
CREATE TABLE accounts (
    account_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    balance DECIMAL(12,2) DEFAULT 0,
    account_type ENUM('savings', 'current'),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- TRANSACTIONS
CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    from_account INT,
    to_account INT,
    amount DECIMAL(12,2),
    transaction_type VARCHAR(50),
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- LOGS (for trigger demo)
CREATE TABLE transaction_logs (
    log_id INT PRIMARY KEY AUTO_INCREMENT,
    transaction_id INT,
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- INDEX (performance 🔥)
CREATE INDEX idx_accounts_user ON accounts(user_id);

-- TRIGGER (auto logging)
DELIMITER //
CREATE TRIGGER after_transaction
AFTER INSERT ON transactions
FOR EACH ROW
BEGIN
    INSERT INTO transaction_logs(transaction_id, message)
    VALUES (NEW.transaction_id, 'Transaction Completed');
END;
//
DELIMITER ;