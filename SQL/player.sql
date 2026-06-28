
create database players;

use players;

create table player(
	id int auto_increment PRIMARY KEY,
    name varchar(50) not null,
    age int not null,
    gender enum("male","female") not null,
    player_num varchar(5) unique not null,
    sport enum("football","cricket","badminton") not null,
    country varchar(20) not null,
    world_cup_appearance int default 0
);
