CREATE DATABASE IF NOT EXISTS cashapp;

use cashapp;

-- initialize tables --
create table user(user_id varchar(5), contact_number varchar(12), email_address varchar(30),name varchar(60), birthdate date, age int(3), constraint primary key (user_id));
create table friend_group(group_id varchar(5), group_name varchar(20), num_of_mem int(2), date_created date, constraint primary key(group_id));
create table expense(expense_id varchar(5), balance int(10), date_made date, date_paid date, is_paid_by varchar(60), user_id varchar(5), group_id varchar(5), constraint primary key(expense_id), constraint expense_userid_fk foreign key(user_id) references user(user_id), constraint expense_groupid_fk foreign key(group_id) references friend_group(group_id));
create table belongs_to(user_id varchar(5), group_id varchar(5), constraint primary key(user_id,group_id));

    -- Insert values into the 'user' table
INSERT INTO user (user_id, contact_number, email_address, name, birthdate, age)
VALUES
  ('00001', '1234567890', 'user1@example.com', 'John Doe', '1990-01-01', 33),
  ('00002', '2345678901', 'user2@example.com', 'Jane Smith', '1992-05-15', 31),
  ('00003', '3456789012', 'user3@example.com', 'David Johnson', '1985-08-21', 38),
  ('00004', '4567890123', 'user4@example.com', 'Emily Davis', '1998-11-10', 25),
  ('00005', '5678901234', 'user5@example.com', 'Michael Brown', '1993-04-03', 30),
  ('00006', '6789012345', 'user6@example.com', 'Sophia Wilson', '1991-07-27', 32),
  ('00007', '7890123456', 'user7@example.com', 'Jacob Martinez', '1987-02-14', 36),
  ('00008', '8901234567', 'user8@example.com', 'Olivia Anderson', '1996-09-08', 27),
  ('00009', '9012345678', 'user9@example.com', 'William Taylor', '1994-12-29', 29),
  ('00010', '0123456789', 'user10@example.com', 'Ava Thomas', '1999-03-18', 24);

-- Insert values into the 'friend_group' table
INSERT INTO friend_group (group_id, group_name, num_of_mem, date_created)
VALUES
  ('00001', 'Work Friends', 5, '2022-01-01'),
  ('00002', 'College Buddies', 8, '2020-05-15'),
  ('00003', 'Family Circle', 10, '2015-08-21'),
  ('00004', 'Sports Team', 15, '2018-11-10'),
  ('00005', 'Book Club', 12, '2019-04-03'),
  ('00006', 'Travel Enthusiasts', 6, '2021-07-27'),
  ('00007', 'Neighborhood Crew', 9, '2017-02-14'),
  ('00008', 'Music Lovers', 7, '2016-09-08'),
  ('00009', 'Gaming Squad', 10, '2014-12-29'),
  ('00010', 'Foodies', 12, '2019-03-18');

-- Insert values into the 'expense' table
INSERT INTO expense (expense_id, balance, date_made, date_paid, is_paid_by, user_id, group_id)
VALUES
  ('00001', 100, '2023-01-01', '2023-01-05', 'user1', '00001', '00001'),
  ('00002', 50, '2023-02-10', '2023-02-12', 'user2', '00002', '00002'),
  ('00003', 75, '2023-03-15', '2023-03-18', 'user3', '00003', '00003'),
  ('00004', 200, '2023-04-20', '2023-04-25', 'user4', '00004', '00004'),
  ('00005', 120, '2023-05-25', '2023-05-28', 'user5', '00005', '00005'),
  ('00006', 80, '2023-06-30', '2023-07-02', 'user6', '00006', '00006'),
  ('00007', 150, '2023-07-05', NULL, 'user7', '00007', '00007'),
  ('00008', 90, '2023-08-10', NULL, 'user8', '00008', '00008'),
  ('00009', 110, '2023-09-15', NULL, 'user9', '00009', '00009'),
  ('00010', 65, '2023-10-20', NULL, 'user10', '00010', '00010');

-- Insert values into the 'belongs_to' table
INSERT INTO belongs_to (user_id, group_id)
VALUES
  ('00001', '00001'),
  ('00002', '00002'),
  ('00003', '00003'),
  ('00004', '00004'),
  ('00005', '00005'),
  ('00006', '00006'),
  ('00007', '00007'),
  ('00008', '00008'),
  ('00009', '00009'),
  ('00010', '00010');


