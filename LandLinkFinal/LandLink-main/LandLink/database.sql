-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: landlink
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `buyer_requirements`
--

DROP TABLE IF EXISTS `buyer_requirements`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `buyer_requirements` (
  `requirement_id` int NOT NULL AUTO_INCREMENT,
  `buyer_id` int NOT NULL,
  `property_type` varchar(50) NOT NULL,
  `location` varchar(100) NOT NULL,
  `min_price` decimal(12,2) DEFAULT NULL,
  `max_price` decimal(12,2) DEFAULT NULL,
  `min_size` int DEFAULT NULL,
  `max_size` int DEFAULT NULL,
  `rooms` int DEFAULT NULL,
  `furnished` tinyint(1) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`requirement_id`),
  KEY `buyer_id` (`buyer_id`),
  CONSTRAINT `buyer_requirements_ibfk_1` FOREIGN KEY (`buyer_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `chk_buyer_requirements_property_type` CHECK ((`property_type` in (_utf8mb4'residential',_utf8mb4'plot/land',_utf8mb4'commercial office'))),
  CONSTRAINT `chk_max_price` CHECK ((`max_price` >= `min_price`)),
  CONSTRAINT `chk_max_size` CHECK ((`max_size` >= `min_size`)),
  CONSTRAINT `chk_min_price` CHECK ((`min_price` >= 0)),
  CONSTRAINT `chk_min_size` CHECK ((`min_size` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `buyer_requirements`
--

LOCK TABLES `buyer_requirements` WRITE;
/*!40000 ALTER TABLE `buyer_requirements` DISABLE KEYS */;
INSERT INTO `buyer_requirements` VALUES (2,1,'residential','G-10',200000.00,300000.00,3,4,3,1,'2026-04-22 06:34:31'),(3,5,'commercial office','i-10',100000.00,200000.00,5,6,3,1,'2026-04-22 09:44:09'),(4,5,'commercial office','i-10',1500000.00,2000000.00,3,4,2,1,'2026-04-22 11:02:41'),(5,5,'plot/land','h-12',10000000.00,40000000.00,5,15,5,0,'2026-04-22 11:32:53'),(6,1,'residential','Bahria Town',5000000.00,10000000.00,5,10,3,1,'2026-04-22 19:04:15'),(7,2,'commercial office','DHA',8000000.00,20000000.00,10,20,NULL,0,'2026-04-22 19:04:15'),(8,1,'plot/land','G-15',2000000.00,5000000.00,5,15,NULL,0,'2026-04-22 19:04:15');
/*!40000 ALTER TABLE `buyer_requirements` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `matches`
--

DROP TABLE IF EXISTS `matches`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `matches` (
  `match_id` int NOT NULL AUTO_INCREMENT,
  `buyer_id` int DEFAULT NULL,
  `property_id` int DEFAULT NULL,
  `matched_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`match_id`),
  UNIQUE KEY `unique_match` (`buyer_id`,`property_id`),
  KEY `property_id` (`property_id`),
  CONSTRAINT `matches_ibfk_1` FOREIGN KEY (`buyer_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `matches_ibfk_2` FOREIGN KEY (`property_id`) REFERENCES `properties` (`property_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `matches`
--

LOCK TABLES `matches` WRITE;
/*!40000 ALTER TABLE `matches` DISABLE KEYS */;
INSERT INTO `matches` VALUES (13,5,2,'2026-04-22 11:35:22'),(14,1,3,'2026-04-22 11:35:22'),(15,5,4,'2026-04-22 11:35:22'),(16,5,5,'2026-04-22 11:35:22');
/*!40000 ALTER TABLE `matches` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `messages`
--

DROP TABLE IF EXISTS `messages`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `messages` (
  `message_id` int NOT NULL AUTO_INCREMENT,
  `sender_id` int NOT NULL,
  `receiver_id` int NOT NULL,
  `message` text NOT NULL,
  `sent_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`message_id`),
  KEY `sender_id` (`sender_id`),
  KEY `receiver_id` (`receiver_id`),
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `messages`
--

LOCK TABLES `messages` WRITE;
/*!40000 ALTER TABLE `messages` DISABLE KEYS */;
INSERT INTO `messages` VALUES (1,1,5,'Hey zainab!','2026-04-22 10:48:01'),(2,5,6,'hey','2026-04-22 11:03:05'),(3,1,6,'Hello','2026-04-22 15:07:28'),(4,8,5,'hey','2026-04-22 16:56:20'),(5,5,8,'hey','2026-04-22 16:57:31'),(10,1,11,'Hi, I am interested in your Bahria Town property.','2026-04-22 19:08:43'),(11,11,1,'Sure, let me know when you want to visit.','2026-04-22 19:08:43'),(12,10,12,'Is the DHA office still available?','2026-04-22 19:08:43'),(13,12,10,'Yes, it is available.','2026-04-22 19:08:43'),(14,5,6,'Can you share details about the Rawalpindi house?','2026-04-22 19:08:43'),(15,6,5,'Yes, I will send you the details shortly.','2026-04-22 19:08:43');
/*!40000 ALTER TABLE `messages` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `properties`
--

DROP TABLE IF EXISTS `properties`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `properties` (
  `property_id` int NOT NULL AUTO_INCREMENT,
  `agent_id` int NOT NULL,
  `property_type` varchar(50) NOT NULL,
  `location` varchar(100) NOT NULL,
  `price` decimal(12,2) NOT NULL,
  `min_price` decimal(12,2) DEFAULT NULL,
  `size` int NOT NULL,
  `rooms` int DEFAULT NULL,
  `furnished` tinyint(1) DEFAULT NULL,
  `status` enum('available','under_offer','sold') DEFAULT 'available',
  `description` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`property_id`),
  KEY `agent_id` (`agent_id`),
  CONSTRAINT `properties_ibfk_1` FOREIGN KEY (`agent_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `chk_price_positive` CHECK ((`price` > 0)),
  CONSTRAINT `chk_properties_property_type` CHECK ((`property_type` in (_utf8mb4'residential',_utf8mb4'plot/land',_utf8mb4'commercial office'))),
  CONSTRAINT `chk_size_positive` CHECK ((`size` > 0))
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `properties`
--

LOCK TABLES `properties` WRITE;
/*!40000 ALTER TABLE `properties` DISABLE KEYS */;
INSERT INTO `properties` VALUES (1,2,'residential','F-7',300000.00,NULL,5,3,1,'available','Brand New','2026-04-21 19:48:56'),(2,6,'commercial office','i-10',1500000.00,NULL,2,1,1,'available','','2026-04-22 09:48:14'),(3,6,'residential','g-10',200000.00,NULL,4,2,1,'available','','2026-04-22 11:07:24'),(4,6,'plot/land','h-12',30000000.00,NULL,10,3,0,'available','','2026-04-22 11:31:44'),(5,8,'plot/land','H-12',20000000.00,NULL,12,4,0,'available','','2026-04-22 11:35:22'),(18,11,'residential','Bahria Town',7500000.00,NULL,8,3,1,'available','Beautiful 3 bed house','2026-04-22 19:07:07'),(19,11,'plot/land','G-15',3000000.00,NULL,10,NULL,0,'available','Prime location plot','2026-04-22 19:07:07'),(20,12,'commercial office','DHA',15000000.00,NULL,15,NULL,0,'available','Office space in DHA','2026-04-22 19:07:07'),(21,12,'residential','DHA',12000000.00,NULL,12,4,1,'available','Luxury furnished house','2026-04-22 19:07:07'),(22,6,'residential','Rawalpindi',6000000.00,NULL,7,3,0,'available','Affordable family house','2026-04-22 19:07:07'),(23,8,'plot/land','Islamabad',4500000.00,NULL,9,NULL,0,'available','Plot near main road','2026-04-22 19:07:07');
/*!40000 ALTER TABLE `properties` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('buyer','agent','admin') NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email` (`email`),
  CONSTRAINT `chk_users_email` CHECK ((`email` like _utf8mb4'%@%.com')),
  CONSTRAINT `chk_users_password_length` CHECK ((char_length(`password`) >= 6))
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'Ali Khan','ali.khan@gmail.com','123456','buyer','2026-04-21 19:41:46'),(2,'Alia Khan','alia.khan@gmail.com','123456','admin','2026-04-21 19:46:39'),(4,'Admin','admin@gmail.com','123456','admin','2026-04-21 22:04:09'),(5,'Zainab Naqqi','znaqqi@gmail.com','123456','buyer','2026-04-22 09:37:50'),(6,'Capital estates','capital.estates@gmail.com','123456','agent','2026-04-22 09:47:02'),(8,'Alina Khan','alina.khan@gmail.com','123456','agent','2026-04-22 11:34:28'),(9,'Jenny ','jenn@gmail.com','123456','buyer','2026-04-22 17:17:48'),(10,'Sara Ahmed','sara@gmail.com','1256432','buyer','2026-04-22 19:03:45'),(11,'Usman Realtor','usman@gmail.com','230978','agent','2026-04-22 19:03:45'),(12,'Zain Properties','zain@gmail.com','323232','agent','2026-04-22 19:03:45');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-23 10:33:39
