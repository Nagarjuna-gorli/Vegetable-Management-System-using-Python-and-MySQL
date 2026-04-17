create database vegetable_shop;
use vegetable_shop;

#inventory Table
create table inventory(item varchar(30) primary key , qty float, c_p float, s_p float);
select * from inventory; 
DESC inventory;

#Customer Table
create table customers(id int auto_increment primary key, name varchar(20), m_no varchar(10) , email varchar(30));
select * from customers;

#Orders Table
create table orders(ord_id int primary key,item_name varchar(30),qty float, price float );
ALTER TABLE orders MODIFY ord_id INT AUTO_INCREMENT;
select * from orders;
ALTER TABLE orders ADD customer_id INT;

SELECT c.id, c.name, c.m_no, c.email, o.item_name, o.qty
FROM customers c
JOIN orders o ON c.id = o.customer_id;

ALTER TABLE orders 
ADD FOREIGN KEY (customer_id) REFERENCES customers(id);

SET FOREIGN_KEY_CHECKS = 0;

TRUNCATE TABLE orders;
TRUNCATE TABLE customers;

SET FOREIGN_KEY_CHECKS = 1;

