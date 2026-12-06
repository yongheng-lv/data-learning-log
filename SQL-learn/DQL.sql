-- Active: 1796308416928@@127.0.0.1@3306@learn_sql
/*
查询
*/
select id,name from people;
select * from people where gender = '男';  # 过滤查询

select gender,AVG(age),sum(age),min(age),max(age),count(*) from people group by gender;  # 分组聚合

select * from people order by age asc limit 2, 2;  # 排序查询 asc（升）desc（降）