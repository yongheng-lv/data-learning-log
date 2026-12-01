-- MySQL dump 10.13  Distrib 26.7.0, for macos15 (x86_64)
--
-- Host: localhost    Database: learn_sql
-- ------------------------------------------------------
-- Server version	26.7.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
SET @MYSQLDUMP_TEMP_LOG_BIN = @@SESSION.SQL_LOG_BIN;
SET @@SESSION.SQL_LOG_BIN= 0;

--
-- GTID state at the beginning of the backup 
--

SET @@GLOBAL.GTID_PURGED=/*!80000 '+'*/ 'dc0cb480-ecc0-11f1-96fe-d6605db369f4:1-18';

--
-- Table structure for table `course`
--

DROP TABLE IF EXISTS `course`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `course` (
  `id` int NOT NULL COMMENT '课程号',
  `name` varchar(30) NOT NULL COMMENT '课程名',
  `credit` decimal(3,1) DEFAULT NULL COMMENT '学分',
  `teacher` varchar(20) DEFAULT NULL COMMENT '任课老师',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='课程表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `course`
--

LOCK TABLES `course` WRITE;
/*!40000 ALTER TABLE `course` DISABLE KEYS */;
INSERT INTO `course` VALUES (1,'数据库原理',4.0,'王老师'),(2,'Python程序设计',3.5,'李老师'),(3,'数据结构',4.0,'张老师'),(4,'计算机网络',3.0,'刘老师'),(5,'操作系统',4.0,'陈老师'),(6,'算法设计',2.5,'赵老师');
/*!40000 ALTER TABLE `course` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `score`
--

DROP TABLE IF EXISTS `score`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `score` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '主键',
  `student_id` int NOT NULL COMMENT '学号',
  `course_id` int NOT NULL COMMENT '课程号',
  `term` varchar(20) DEFAULT NULL COMMENT '学期',
  `score` decimal(5,1) DEFAULT NULL COMMENT '分数，NULL 表示缺考',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_stu_course_term` (`student_id`,`course_id`,`term`),
  KEY `fk_score_course` (`course_id`),
  CONSTRAINT `fk_score_course` FOREIGN KEY (`course_id`) REFERENCES `course` (`id`),
  CONSTRAINT `fk_score_student` FOREIGN KEY (`student_id`) REFERENCES `student` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=53 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='成绩表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `score`
--

LOCK TABLES `score` WRITE;
/*!40000 ALTER TABLE `score` DISABLE KEYS */;
INSERT INTO `score` VALUES (1,1,1,'2024-2025-1',88.0),(2,1,2,'2024-2025-1',92.5),(3,1,3,'2024-2025-1',76.0),(4,2,1,'2024-2025-1',95.0),(5,2,2,'2024-2025-1',89.0),(6,2,3,'2024-2025-1',91.5),(7,3,1,'2024-2025-1',58.0),(8,3,2,'2024-2025-1',67.5),(9,3,3,'2024-2025-1',NULL),(10,4,1,'2024-2025-1',78.5),(11,4,3,'2024-2025-1',82.0),(12,4,4,'2024-2025-1',90.0),(13,5,1,'2024-2025-1',84.0),(14,5,2,'2024-2025-1',79.5),(15,5,4,'2024-2025-1',66.0),(16,6,1,'2024-2025-1',91.0),(17,6,3,'2024-2025-1',88.5),(18,6,5,'2024-2025-1',73.0),(19,7,2,'2024-2025-1',96.0),(20,7,3,'2024-2025-1',85.0),(21,7,5,'2024-2025-1',80.5),(22,8,1,'2024-2025-1',62.0),(23,8,4,'2024-2025-1',71.5),(24,9,1,'2024-2025-1',87.0),(25,9,2,'2024-2025-1',83.0),(26,9,5,'2024-2025-1',92.0),(27,10,3,'2024-2025-1',74.0),(28,10,4,'2024-2025-1',68.5),(29,11,1,'2024-2025-1',99.0),(30,11,3,'2024-2025-1',94.5),(31,11,5,'2024-2025-1',89.0),(32,1,4,'2024-2025-2',81.0),(33,1,5,'2024-2025-2',77.5),(34,2,4,'2024-2025-2',93.0),(35,2,5,'2024-2025-2',96.5),(36,3,4,'2024-2025-2',55.0),(37,3,5,'2024-2025-2',61.0),(38,4,2,'2024-2025-2',86.0),(39,4,5,'2024-2025-2',79.0),(40,5,3,'2024-2025-2',70.5),(41,5,5,'2024-2025-2',74.0),(42,6,2,'2024-2025-2',90.5),(43,6,4,'2024-2025-2',85.5),(44,7,4,'2024-2025-2',78.0),(45,8,2,'2024-2025-2',88.0),(46,8,3,'2024-2025-2',81.5),(47,9,3,'2024-2025-2',84.5),(48,9,4,'2024-2025-2',76.0),(49,10,1,'2024-2025-2',72.0),(50,10,5,'2024-2025-2',69.0),(51,11,2,'2024-2025-2',97.5),(52,11,4,'2024-2025-2',91.0);
/*!40000 ALTER TABLE `score` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `student`
--

DROP TABLE IF EXISTS `student`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `student` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '学号',
  `name` varchar(20) NOT NULL COMMENT '姓名',
  `gender` enum('男','女') DEFAULT '男' COMMENT '性别',
  `birth` date DEFAULT NULL COMMENT '出生日期',
  `class_name` varchar(20) DEFAULT NULL COMMENT '班级',
  `city` varchar(20) DEFAULT NULL COMMENT '城市',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='学生表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `student`
--

LOCK TABLES `student` WRITE;
/*!40000 ALTER TABLE `student` DISABLE KEYS */;
INSERT INTO `student` VALUES (1,'张伟','男','2003-05-12','计算机2301','北京'),(2,'李静','女','2003-08-23','计算机2301','上海'),(3,'王强','男','2002-11-02','计算机2301','广州'),(4,'赵敏','女','2003-01-19','计算机2302','北京'),(5,'陈晨','男','2003-07-30','计算机2302','深圳'),(6,'刘洋','女','2002-12-15','计算机2302','杭州'),(7,'孙鹏','男','2003-03-08','软件2301','成都'),(8,'周悦','女','2003-09-21','软件2301','上海'),(9,'吴磊','男','2002-10-05','软件2301','北京'),(10,'郑爽','女','2003-04-17','软件2302','广州'),(11,'冯雪','女','2003-06-11','软件2302','深圳'),(12,'何伟','男','2003-02-28','软件2302','杭州');
/*!40000 ALTER TABLE `student` ENABLE KEYS */;
UNLOCK TABLES;
SET @@SESSION.SQL_LOG_BIN = @MYSQLDUMP_TEMP_LOG_BIN;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-01 16:39:27
