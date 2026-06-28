-- line comment
-- list all databases

show databases;

-- create database

create database sellit_db;

-- switch to sellit_db

use sellit_db;

-- create table vehicle

create table vehicle(
	id int auto_increment PRIMARY KEY,
    name varchar(200) not null,
    price decimal(10,2) not null,
    model varchar(10) not null,
    fuel_type enum("petrol","diesel","ev","cng") not null,
    running_km int default 100,
    location varchar(50) not null,
    contact varchar(12) not null,
    owner_type enum("single","second","third","others") default "single"
);

-- describe the table vehicle

desc vehicle;

-- insert column and values into the table vehicle

insert into vehicle (name,price,model,fuel_type,running_km,location,contact,owner_type) values 
					("activa",75000.00,2019,"petrol",9762,"malappuram",9246543715,"third"),
                    ("pulsur",180000.00,2017,"petrol",10254,"kollam",7539428614,"second"),
                    ("bmw",20675000.00,2020,"ev",19762,"ernamkulam",7254937516,"single");

-- display table 

select * from vehicle;