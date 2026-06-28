
create database if not exists social_media_db;

use social_media_db;

drop table if exists post;

create table post(
	id int auto_increment primary key,
    title varchar(50) not null,
    user varchar(50) not null,
    description varchar(200) not null
    );
    
drop table if exists comment;

create table comment(
	id int auto_increment primary key,
    message varchar(200) not null,
    post_id int not null
);