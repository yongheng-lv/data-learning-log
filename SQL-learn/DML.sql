-- Active: 1796114723157@@127.0.0.1@3306@learn_sql
-- ============================================================
--  DML 练习：插入 / 更新 / 删除
--  用法：光标放到某条语句里，按 Cmd + Enter 执行光标所在那条
--  想一次全跑：全选后按 Cmd + Enter
--  库：learn_sql（学生12 / 课程6 / 成绩52）
--  注意：UPDATE / DELETE 会改数据，练完用文件末尾的语句还原
-- ============================================================

-- ---------- 先看现状 ----------
SELECT COUNT(*) AS 当前学生数 FROM learn_sql.student;

-- ---------- 1. INSERT 插入 ----------
-- 插入一个学生（id 自增，不用写）
INSERT INTO learn_sql.student (name, gender, birth, class_name, city)
VALUES ('测试同学', '男', '2005-03-15', '测试班', '上海');

-- 插入后确认（应该变成 13）
SELECT COUNT(*) AS 插入后学生数 FROM learn_sql.student;
SELECT * FROM learn_sql.student WHERE name = '测试同学';

-- ---------- 2. UPDATE 更新 ----------
-- 把刚插入的学生城市改成北京
UPDATE learn_sql.student
SET city = '北京'
WHERE name = '测试同学';

-- 确认修改结果
SELECT name, city FROM learn_sql.student WHERE name = '测试同学';

-- ---------- 3. DELETE 删除 ----------
-- 删掉测试学生
DELETE FROM learn_sql.student
WHERE name = '测试同学';

-- 确认还原（应该回到 12）
SELECT COUNT(*) AS 删除后学生数 FROM learn_sql.student;

-- ---------- 安全还原（如果中途改乱了，执行这段）----------
-- DELETE FROM learn_sql.student WHERE name = '测试同学';
