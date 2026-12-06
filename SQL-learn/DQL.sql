-- Active: 1796308416928@@127.0.0.1@3306@learn_sql
/*
查询
*/
select id,name from people;
select * from student where gender = '男';  # 过滤查询

select gender,AVG(age),sum(age),min(age),max(age) from student group by gender;  # 分组查询