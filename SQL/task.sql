
create database if not exists task_db;

use task_db;

drop table if exists user;

create table user(
	id int auto_increment primary key,
    name varchar(20) not null,
    phone varchar(12) not null
);

insert into user (name,phone) values ("hari","7547964531"),("aravind","9864725316"),("aswin","7638421692"),
									("rohan","9751397312");
                                    
select * from user;

create table task(
	id int auto_increment primary key,
    title varchar(50) not null,
    status enum("pending","completed") default "pending",
    owner int not null
);

desc task;

insert into task(title,status,owner) values ("admission fee","pending",2),
											("grocery","pending",1),
                                            ("credit card bill","pending",2),
                                            ("car wash","pending",1),
                                            ("bike challan","pending",3);
                                            
select * from task;

-- inner join

select user.name,task.title from user inner join task on user.id = task.owner;	

-- left join

select user.name,task.title from user left join task on user.id = task.owner;

-- right join

select user.name,task.title from user right join task on user.id = task.owner;