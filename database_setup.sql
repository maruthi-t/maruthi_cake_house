
mysql> use maruthicakehouse;
Database changed


mysql> CREATE TABLE IF NOT EXISTS users (
    ->     id          INT AUTO_INCREMENT PRIMARY KEY,
    ->     name        VARCHAR(100)  NOT NULL,
    ->     email       VARCHAR(150)  NOT NULL UNIQUE,
    ->     password    VARCHAR(255)  NOT NULL,
    ->     created_at  DATETIME      DEFAULT CURRENT_TIMESTAMP
    -> );
Query OK, 0 rows affected (0.10 sec)


mysql> CREATE TABLE IF NOT EXISTS order_history (
    ->     id              INT AUTO_INCREMENT PRIMARY KEY,
    ->     user_email      VARCHAR(150)  NOT NULL,
    ->     cake_name       VARCHAR(200)  NOT NULL,
    ->     price           INT           NOT NULL,
    ->     quantity        INT           NOT NULL DEFAULT 1,
    ->     payment_method  VARCHAR(50)   NOT NULL,
    ->     address_city    VARCHAR(100),
    ->     address_house   VARCHAR(255),
    ->     ordered_at      DATETIME      DEFAULT CURRENT_TIMESTAMP,
    ->     status          VARCHAR(50)   DEFAULT 'Confirmed'
    -> );
Query OK, 0 rows affected (0.04 sec)


mysql> CREATE TABLE IF NOT EXISTS login_history (
    ->     id          INT AUTO_INCREMENT PRIMARY KEY,
    ->     email       VARCHAR(150)  NOT NULL,
    ->     action      VARCHAR(50)   NOT NULL,
    ->     timestamp   DATETIME      DEFAULT CURRENT_TIMESTAMP
    -> );
Query OK, 0 rows affected (0.04 sec)

mysql> show tables;
+----------------------------+
| Tables_in_maruthicakehouse |
+----------------------------+
| login_history              |
| order_history              |
| users                      |
+----------------------------+
3 rows in set (0.05 sec)

mysql> describe users;
+------------+--------------+------+-----+-------------------+-------------------+
| Field      | Type         | Null | Key | Default           | Extra             |
+------------+--------------+------+-----+-------------------+-------------------+
| id         | int          | NO   | PRI | NULL              | auto_increment    |
| name       | varchar(100) | NO   |     | NULL              |                   |
| email      | varchar(150) | NO   | UNI | NULL              |                   |
| password   | varchar(255) | NO   |     | NULL              |                   |
| created_at | datetime     | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED |
+------------+--------------+------+-----+-------------------+-------------------+
5 rows in set (0.01 sec)

mysql> describe order_history;
+----------------+--------------+------+-----+-------------------+-------------------+
| Field          | Type         | Null | Key | Default           | Extra             |
+----------------+--------------+------+-----+-------------------+-------------------+
| id             | int          | NO   | PRI | NULL              | auto_increment    |
| user_email     | varchar(150) | NO   |     | NULL              |                   |
| cake_name      | varchar(200) | NO   |     | NULL              |                   |
| price          | int          | NO   |     | NULL              |                   |
| quantity       | int          | NO   |     | 1                 |                   |
| payment_method | varchar(50)  | NO   |     | NULL              |                   |
| address_city   | varchar(100) | YES  |     | NULL              |                   |
| address_house  | varchar(255) | YES  |     | NULL              |                   |
| ordered_at     | datetime     | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED |
| status         | varchar(50)  | YES  |     | Confirmed         |                   |
+----------------+--------------+------+-----+-------------------+-------------------+
10 rows in set (0.00 sec)

mysql> describe login_history;
+-----------+--------------+------+-----+-------------------+-------------------+
| Field     | Type         | Null | Key | Default           | Extra             |
+-----------+--------------+------+-----+-------------------+-------------------+
| id        | int          | NO   | PRI | NULL              | auto_increment    |
| email     | varchar(150) | NO   |     | NULL              |                   |
| action    | varchar(50)  | NO   |     | NULL              |                   |
| timestamp | datetime     | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED |
+-----------+--------------+------+-----+-------------------+-------------------+
4 rows in set (0.00 sec)

mysql> SELECT name FROM users;
Empty set (0.00 sec)












