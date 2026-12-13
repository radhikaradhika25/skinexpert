/*
SQLyog Community v13.2.1 (64 bit)
MySQL - 10.4.32-MariaDB : Database - skindisease
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`skindisease` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */;

USE `skindisease`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=69 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add disease',7,'add_disease'),
(26,'Can change disease',7,'change_disease'),
(27,'Can delete disease',7,'delete_disease'),
(28,'Can view disease',7,'view_disease'),
(29,'Can add login',8,'add_login'),
(30,'Can change login',8,'change_login'),
(31,'Can delete login',8,'delete_login'),
(32,'Can view login',8,'view_login'),
(33,'Can add doctor',9,'add_doctor'),
(34,'Can change doctor',9,'change_doctor'),
(35,'Can delete doctor',9,'delete_doctor'),
(36,'Can view doctor',9,'view_doctor'),
(37,'Can add chat',10,'add_chat'),
(38,'Can change chat',10,'change_chat'),
(39,'Can delete chat',10,'delete_chat'),
(40,'Can view chat',10,'view_chat'),
(41,'Can add patient',11,'add_patient'),
(42,'Can change patient',11,'change_patient'),
(43,'Can delete patient',11,'delete_patient'),
(44,'Can view patient',11,'view_patient'),
(45,'Can add feedback',12,'add_feedback'),
(46,'Can change feedback',12,'change_feedback'),
(47,'Can delete feedback',12,'delete_feedback'),
(48,'Can view feedback',12,'view_feedback'),
(49,'Can add doctorreview',13,'add_doctorreview'),
(50,'Can change doctorreview',13,'change_doctorreview'),
(51,'Can delete doctorreview',13,'delete_doctorreview'),
(52,'Can view doctorreview',13,'view_doctorreview'),
(53,'Can add patientreview',14,'add_patientreview'),
(54,'Can change patientreview',14,'change_patientreview'),
(55,'Can delete patientreview',14,'delete_patientreview'),
(56,'Can view patientreview',14,'view_patientreview'),
(57,'Can add shedule',15,'add_shedule'),
(58,'Can change shedule',15,'change_shedule'),
(59,'Can delete shedule',15,'delete_shedule'),
(60,'Can view shedule',15,'view_shedule'),
(61,'Can add appoinment',16,'add_appoinment'),
(62,'Can change appoinment',16,'change_appoinment'),
(63,'Can delete appoinment',16,'delete_appoinment'),
(64,'Can view appoinment',16,'view_appoinment'),
(65,'Can add symptom',17,'add_symptom'),
(66,'Can change symptom',17,'change_symptom'),
(67,'Can delete symptom',17,'delete_symptom'),
(68,'Can view symptom',17,'view_symptom');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(16,'myapp','appoinment'),
(10,'myapp','chat'),
(7,'myapp','disease'),
(9,'myapp','doctor'),
(13,'myapp','doctorreview'),
(12,'myapp','feedback'),
(8,'myapp','login'),
(11,'myapp','patient'),
(14,'myapp','patientreview'),
(15,'myapp','shedule'),
(17,'myapp','symptom'),
(6,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2024-04-12 05:19:52.080946'),
(2,'auth','0001_initial','2024-04-12 05:19:52.806161'),
(3,'admin','0001_initial','2024-04-12 05:19:53.092785'),
(4,'admin','0002_logentry_remove_auto_add','2024-04-12 05:19:53.108530'),
(5,'admin','0003_logentry_add_action_flag_choices','2024-04-12 05:19:53.124352'),
(6,'contenttypes','0002_remove_content_type_name','2024-04-12 05:19:53.203964'),
(7,'auth','0002_alter_permission_name_max_length','2024-04-12 05:19:53.297636'),
(8,'auth','0003_alter_user_email_max_length','2024-04-12 05:19:53.313488'),
(9,'auth','0004_alter_user_username_opts','2024-04-12 05:19:53.329132'),
(10,'auth','0005_alter_user_last_login_null','2024-04-12 05:19:53.392338'),
(11,'auth','0006_require_contenttypes_0002','2024-04-12 05:19:53.392338'),
(12,'auth','0007_alter_validators_add_error_messages','2024-04-12 05:19:53.407963'),
(13,'auth','0008_alter_user_username_max_length','2024-04-12 05:19:53.431064'),
(14,'auth','0009_alter_user_last_name_max_length','2024-04-12 05:19:53.439920'),
(15,'auth','0010_alter_group_name_max_length','2024-04-12 05:19:53.463544'),
(16,'auth','0011_update_proxy_permissions','2024-04-12 05:19:53.471568'),
(17,'auth','0012_alter_user_first_name_max_length','2024-04-12 05:19:53.501967'),
(18,'myapp','0001_initial','2024-04-12 05:19:54.577884'),
(19,'sessions','0001_initial','2024-04-12 05:19:54.625516'),
(20,'myapp','0002_alter_feedback_date','2024-04-19 03:47:07.707812'),
(21,'myapp','0003_doctorreview_doctor_alter_doctorreview_date','2024-04-19 04:16:38.624997'),
(22,'myapp','0004_alter_patientreview_date','2024-04-19 05:04:17.484329'),
(23,'myapp','0005_remove_doctor_photo_alter_doctor_phone','2024-04-25 04:36:29.090360'),
(24,'myapp','0006_doctor_photo_alter_doctor_phone_alter_doctor_pin','2024-04-25 04:36:29.576981');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('uvhcjb7ma2t7uvrh1l4uwscxv71v04qo','eyJsaWQiOjE1fQ:1rzs6y:YW8WTkBtzQFucr6A1aorTc69Ad28xSkVTfL1dKl8-0g','2024-05-09 05:57:36.959263');

/*Table structure for table `myapp_appoinment` */

DROP TABLE IF EXISTS `myapp_appoinment`;

CREATE TABLE `myapp_appoinment` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Date` varchar(500) NOT NULL,
  `Status` varchar(100) NOT NULL,
  `PATIENT_id` bigint(20) NOT NULL,
  `SHEDULE_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_appoinment_PATIENT_id_bc2f172f_fk_myapp_patient_id` (`PATIENT_id`),
  KEY `myapp_appoinment_SHEDULE_id_231c490a_fk_myapp_shedule_id` (`SHEDULE_id`),
  CONSTRAINT `myapp_appoinment_PATIENT_id_bc2f172f_fk_myapp_patient_id` FOREIGN KEY (`PATIENT_id`) REFERENCES `myapp_patient` (`id`),
  CONSTRAINT `myapp_appoinment_SHEDULE_id_231c490a_fk_myapp_shedule_id` FOREIGN KEY (`SHEDULE_id`) REFERENCES `myapp_shedule` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_appoinment` */

insert  into `myapp_appoinment`(`id`,`Date`,`Status`,`PATIENT_id`,`SHEDULE_id`) values 
(3,'12/4/2024','confirm',9,2);

/*Table structure for table `myapp_chat` */

DROP TABLE IF EXISTS `myapp_chat`;

CREATE TABLE `myapp_chat` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Chat` varchar(100) NOT NULL,
  `Date` varchar(500) NOT NULL,
  `FROM_id` bigint(20) NOT NULL,
  `TO_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_chat_FROM_id_40448df2_fk_myapp_login_id` (`FROM_id`),
  KEY `myapp_chat_TO_id_19f41c9f_fk_myapp_login_id` (`TO_id`),
  CONSTRAINT `myapp_chat_FROM_id_40448df2_fk_myapp_login_id` FOREIGN KEY (`FROM_id`) REFERENCES `myapp_login` (`id`),
  CONSTRAINT `myapp_chat_TO_id_19f41c9f_fk_myapp_login_id` FOREIGN KEY (`TO_id`) REFERENCES `myapp_login` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_chat` */

/*Table structure for table `myapp_disease` */

DROP TABLE IF EXISTS `myapp_disease`;

CREATE TABLE `myapp_disease` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Name` varchar(100) NOT NULL,
  `photo` varchar(500) NOT NULL,
  `Description` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_disease` */

insert  into `myapp_disease`(`id`,`Name`,`photo`,`Description`) values 
(3,'acne','/media/240419-090225.jpg','dead skin buildup'),
(4,'peeling skin ','/media/240425-101316.jpg','skin peeling');

/*Table structure for table `myapp_doctor` */

DROP TABLE IF EXISTS `myapp_doctor`;

CREATE TABLE `myapp_doctor` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Name` varchar(100) NOT NULL,
  `gender` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `Age` varchar(100) NOT NULL,
  `place` varchar(100) NOT NULL,
  `post` varchar(100) NOT NULL,
  `pin` varchar(100) NOT NULL,
  `district` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `phone` varchar(100) NOT NULL,
  `LOGIN_id` bigint(20) NOT NULL,
  `photo` varchar(500) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_doctor_LOGIN_id_07e43244_fk_myapp_login_id` (`LOGIN_id`),
  CONSTRAINT `myapp_doctor_LOGIN_id_07e43244_fk_myapp_login_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `myapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_doctor` */

insert  into `myapp_doctor`(`id`,`Name`,`gender`,`email`,`Age`,`place`,`post`,`pin`,`district`,`status`,`phone`,`LOGIN_id`,`photo`) values 
(1,'prabina','female','prabina@gmail.com','28','atholi','atholi','673317','kozhikode','approved','793487598375',2,'1'),
(2,'abhinavsanthosh','male','abinav@gmail.com','30','cherukulam','makkada','673611','kozhikode','rejected','3638472687',3,'1'),
(3,'sneha','radio','sneha@gmail.com','23','','','','','','',5,'1'),
(4,'sneha','radio','sneha@gmail.com','23','ulliyeri','uliyeri','673301','kozhikode','','',6,'1'),
(5,'sneha','radio','sneha@gmail.com','23','ulliyeri','uliyeri','673301','kozhikode','','',7,'1'),
(6,'s','radio','sneha@gmail.com','23','ulliyeri','uliyeriu','673301','kozhikode','','',8,'1'),
(7,'sneha','radio','sneha@gmail.com','23','ulliyeri','uliyeri','673301','kozhikode','','',9,'1'),
(8,'ew','radio','w','','','','','','','',10,'1'),
(9,'sneha','radio','sneha@gmail.com','23','ulliyeri','uliyeri','673301','kozhikode','','',11,'1'),
(10,'sneha','radio','sneha@gmail.com','23','ulliyeri','uliyeri','673301','kozhikode','','',12,'1'),
(11,'sneha','radio','sneha@gmail.com','23','ulliyeri','uliyeri','673301','kozhikode','','',13,'1'),
(13,'vinaya','radio','vinu@gmail.com','55   ','kallachi','niduparmbh','6733303','kozhikode','approved','46667899909',15,'/media/240425-100832.jpg');

/*Table structure for table `myapp_doctorreview` */

DROP TABLE IF EXISTS `myapp_doctorreview`;

CREATE TABLE `myapp_doctorreview` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Reviews` varchar(100) NOT NULL,
  `Rating` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `PATIENT_id` bigint(20) NOT NULL,
  `DOCTOR_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_doctorreview_PATIENT_id_ce8a6dad_fk_myapp_patient_id` (`PATIENT_id`),
  KEY `myapp_doctorreview_DOCTOR_id_27aae5a3_fk_myapp_doctor_id` (`DOCTOR_id`),
  CONSTRAINT `myapp_doctorreview_DOCTOR_id_27aae5a3_fk_myapp_doctor_id` FOREIGN KEY (`DOCTOR_id`) REFERENCES `myapp_doctor` (`id`),
  CONSTRAINT `myapp_doctorreview_PATIENT_id_ce8a6dad_fk_myapp_patient_id` FOREIGN KEY (`PATIENT_id`) REFERENCES `myapp_patient` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_doctorreview` */

insert  into `myapp_doctorreview`(`id`,`Reviews`,`Rating`,`Date`,`PATIENT_id`,`DOCTOR_id`) values 
(1,'abcd','4','2024-04-19',9,1);

/*Table structure for table `myapp_feedback` */

DROP TABLE IF EXISTS `myapp_feedback`;

CREATE TABLE `myapp_feedback` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Feedback` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `PATIENT_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_feedback_PATIENT_id_d0bf0b1a_fk_myapp_patient_id` (`PATIENT_id`),
  CONSTRAINT `myapp_feedback_PATIENT_id_d0bf0b1a_fk_myapp_patient_id` FOREIGN KEY (`PATIENT_id`) REFERENCES `myapp_patient` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_feedback` */

insert  into `myapp_feedback`(`id`,`Feedback`,`Date`,`PATIENT_id`) values 
(1,'jewjbjfb','2024-04-19',9);

/*Table structure for table `myapp_login` */

DROP TABLE IF EXISTS `myapp_login`;

CREATE TABLE `myapp_login` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `type` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_login` */

insert  into `myapp_login`(`id`,`username`,`password`,`type`) values 
(1,'admin','admin','admin'),
(2,'prabina','12345','doctor'),
(3,'abhinavsanthosh','as1234','reject'),
(4,'anu','242','patient'),
(5,'sneha@gmail.com','','pending'),
(6,'sneha@gmail.com','sneha123','pending'),
(7,'sneha@gmail.com','sneha123','pending'),
(8,'sneha@gmail.com','sneha123','pending'),
(9,'sneha@gmail.com','sneha123','pending'),
(10,'w','','pending'),
(11,'sneha@gmail.com','sneha123','pending'),
(12,'sneha@gmail.com','sneha123','pending'),
(13,'sneha@gmail.com','sneha123','pending'),
(15,'vinu@gmail.com','vinu1234','doctor');

/*Table structure for table `myapp_patient` */

DROP TABLE IF EXISTS `myapp_patient`;

CREATE TABLE `myapp_patient` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Photo` varchar(100) NOT NULL,
  `gender` varchar(100) NOT NULL,
  `Name` varchar(500) NOT NULL,
  `Age` varchar(100) NOT NULL,
  `Place` varchar(100) NOT NULL,
  `post` varchar(100) NOT NULL,
  `Pin` varchar(100) NOT NULL,
  `District` varchar(500) NOT NULL,
  `LOGIN_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_patient_LOGIN_id_bf6bb448_fk_myapp_login_id` (`LOGIN_id`),
  CONSTRAINT `myapp_patient_LOGIN_id_bf6bb448_fk_myapp_login_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `myapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_patient` */

insert  into `myapp_patient`(`id`,`Photo`,`gender`,`Name`,`Age`,`Place`,`post`,`Pin`,`District`,`LOGIN_id`) values 
(9,'','female','anu','13','calicut','koazhikode','673317','calicut',4);

/*Table structure for table `myapp_patientreview` */

DROP TABLE IF EXISTS `myapp_patientreview`;

CREATE TABLE `myapp_patientreview` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Reviews` varchar(100) NOT NULL,
  `Rating` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `PATIENT_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_patientreview_PATIENT_id_3eb00ba5_fk_myapp_patient_id` (`PATIENT_id`),
  CONSTRAINT `myapp_patientreview_PATIENT_id_3eb00ba5_fk_myapp_patient_id` FOREIGN KEY (`PATIENT_id`) REFERENCES `myapp_patient` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_patientreview` */

insert  into `myapp_patientreview`(`id`,`Reviews`,`Rating`,`Date`,`PATIENT_id`) values 
(2,'EFG','3.0','2024-04-19',9);

/*Table structure for table `myapp_shedule` */

DROP TABLE IF EXISTS `myapp_shedule`;

CREATE TABLE `myapp_shedule` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Fromtime` varchar(100) NOT NULL,
  `Totime` varchar(100) NOT NULL,
  `Date` varchar(100) NOT NULL,
  `DOCTOR_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_shedule_DOCTOR_id_56b92f05_fk_myapp_doctor_id` (`DOCTOR_id`),
  CONSTRAINT `myapp_shedule_DOCTOR_id_56b92f05_fk_myapp_doctor_id` FOREIGN KEY (`DOCTOR_id`) REFERENCES `myapp_doctor` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_shedule` */

insert  into `myapp_shedule`(`id`,`Fromtime`,`Totime`,`Date`,`DOCTOR_id`) values 
(2,'15:00','17:00','2024-07-23',13),
(3,'15:04','17:00','2024-04-02',13),
(4,'20:00','21:10','2024-05-09',13),
(5,'12:02','04:05','2024-04-29',13);

/*Table structure for table `myapp_symptom` */

DROP TABLE IF EXISTS `myapp_symptom`;

CREATE TABLE `myapp_symptom` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `Symptom` varchar(100) NOT NULL,
  `DISEASE_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `myapp_symptom_DISEASE_id_49a9e179_fk_myapp_disease_id` (`DISEASE_id`),
  CONSTRAINT `myapp_symptom_DISEASE_id_49a9e179_fk_myapp_disease_id` FOREIGN KEY (`DISEASE_id`) REFERENCES `myapp_disease` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `myapp_symptom` */

insert  into `myapp_symptom`(`id`,`Symptom`,`DISEASE_id`) values 
(6,'peeling feet',4);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
