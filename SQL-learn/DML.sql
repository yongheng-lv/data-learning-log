-- Active: 1796308416928@@127.0.0.1@3306@learn_sql
/*
表的 插入，删除和更新
*/
# 数据插入
create table people(
    id INT,
    name VARCHAR(10),
    age INT
);
insert into people values(3, '周杰轮', 34),(4, '林俊节', 32);
# 数据删除
delete from people where id = 2;    # 删除id为2的记录(>,>=,!=)
delete from people;                 # 删除所有记录
# 数据更新
update people set name = '张学油' where id = 4;    # 更新id为4的记录
update people set name = '吕永恒';                 # 更新所有记录