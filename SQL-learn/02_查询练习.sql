-- Active: 1796114723157@@127.0.0.1@3306@learn_sql
-- ============================================================
--  第 2 步：查询练习（12 句）
--  用法：把光标放到某一条语句里，按 Cmd + Enter，只执行光标所在那一条
--        想一次全跑，就全选后按 Cmd + Enter
-- ============================================================


-- ---------- 第一组：单表查询 ----------

-- 1. 看全部学生
SELECT * FROM learn_sql.student;

-- 2. 只看北京的
SELECT name, city FROM learn_sql.student WHERE city = '北京';

-- 3. 计算机班的，按姓名排序
SELECT name, class_name FROM learn_sql.student
WHERE class_name LIKE '计算机%'
ORDER BY name;

-- 4. 年龄最大的 3 个人
SELECT name, TIMESTAMPDIFF(YEAR, birth, CURDATE()) AS age
FROM learn_sql.student
ORDER BY age DESC
LIMIT 3;

-- 5. 谁缺考了（NULL 的坑）
SELECT s.name, c.name AS 课程
FROM learn_sql.score sc
JOIN learn_sql.student s ON sc.student_id = s.id
JOIN learn_sql.course  c ON sc.course_id  = c.id
WHERE sc.score IS NULL;


-- ---------- 第二组：聚合 ----------

-- 6. 总人数
SELECT COUNT(*) AS 总人数 FROM learn_sql.student;

-- 7. 数据库这门课的分数分布
SELECT AVG(score) AS 平均分, MAX(score) AS 最高, MIN(score) AS 最低
FROM learn_sql.score
WHERE course_id = 1;

-- 8. 每门课的平均分，只要平均分大于 80 的
SELECT course_id, COUNT(*) AS 人数, ROUND(AVG(score), 1) AS 平均分
FROM learn_sql.score
GROUP BY course_id
HAVING AVG(score) > 80;


-- ---------- 第三组：连接 ----------

-- 9. 每人每门课的成绩
SELECT s.name AS 姓名, c.name AS 课程, sc.score AS 分数
FROM learn_sql.score sc
JOIN learn_sql.student s ON sc.student_id = s.id
JOIN learn_sql.course  c ON sc.course_id  = c.id
ORDER BY s.name, c.name;

-- 10. 谁一门课都没选（应该是何伟）
SELECT s.name, s.class_name
FROM learn_sql.student s
LEFT JOIN learn_sql.score sc ON s.id = sc.student_id
WHERE sc.id IS NULL;

-- 11. 哪门课没人选（应该是算法设计）
SELECT c.name
FROM learn_sql.course c
LEFT JOIN learn_sql.score sc ON c.id = sc.course_id
WHERE sc.id IS NULL;


-- ---------- 第四组：进阶 ----------

-- 12. 高于全校平均分的学生
SELECT s.name, sc.score, sc.course_id
FROM learn_sql.score sc
JOIN learn_sql.student s ON sc.student_id = s.id
WHERE sc.score > (SELECT AVG(score) FROM learn_sql.score)
ORDER BY sc.score DESC;

-- 13. 成绩分档
SELECT s.name, sc.score,
       CASE WHEN sc.score >= 90 THEN '优秀'
            WHEN sc.score >= 80 THEN '良好'
            WHEN sc.score >= 60 THEN '及格'
            ELSE '不及格' END AS 等级
FROM learn_sql.score sc
JOIN learn_sql.student s ON sc.student_id = s.id
WHERE sc.course_id = 1;

-- 14. 每门课内部排名（窗口函数）
SELECT c.name AS 课程, s.name AS 姓名, sc.score,
       RANK() OVER (PARTITION BY sc.course_id ORDER BY sc.score DESC) AS 名次
FROM learn_sql.score sc
JOIN learn_sql.student s ON sc.student_id = s.id
JOIN learn_sql.course  c ON sc.course_id  = c.id;
