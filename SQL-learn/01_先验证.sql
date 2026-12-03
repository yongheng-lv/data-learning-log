-- Active: 1796114723157@@127.0.0.1@3306@learn_sql
-- ============================================================
--  第 1 步：验证连接和练习库
--  用法：鼠标点一下下面那条 SELECT，任意位置都行，然后按 Cmd + Enter
--  期望结果：学生数 12 / 课程数 6 / 成绩数 52
-- ============================================================

SELECT
    (SELECT COUNT(*) FROM learn_sql.student) AS 学生数,
    (SELECT COUNT(*) FROM learn_sql.course)  AS 课程数,
    (SELECT COUNT(*) FROM learn_sql.score)   AS 成绩数;
