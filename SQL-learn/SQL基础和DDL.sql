-- Active: 1796114723157@@127.0.0.1@3306@learn_sql
/*
库的相关操作
*/
# 查看数据库
show databases;
# 创建数据库
create database test [charset utf8];
show databases;
# 删除数据库
drop database test;
show databases;
# 使用数据库
use learn_sql;
# 查看当前使用的数据库
select database();
/*
表的相关操作
*/
# 查看有哪些表
use learn_sql;
show tables;
# 创建表
create table people(
    id int,
    name varchar(10),
    age int
);