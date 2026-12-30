-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 30, 2026 at 08:57 AM
-- Server version: 10.11.16-MariaDB
-- PHP Version: 8.3.36

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `old_home_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `admissions`
--

CREATE TABLE `admissions` (
  `id` int(11) NOT NULL,
  `applicationId` varchar(50) NOT NULL,
  `fullName` varchar(150) NOT NULL,
  `gender` varchar(20) NOT NULL,
  `age` int(11) NOT NULL,
  `dateOfBirth` varchar(20) NOT NULL,
  `phone` varchar(30) NOT NULL,
  `address` varchar(255) NOT NULL,
  `guardianName` varchar(150) NOT NULL,
  `guardianPhone` varchar(30) NOT NULL,
  `relationship` varchar(50) NOT NULL,
  `medicalCondition` text NOT NULL,
  `careRequirement` varchar(100) NOT NULL,
  `preferredRoom` varchar(100) NOT NULL,
  `allocatedRoom` varchar(50) NOT NULL,
  `admissionDate` varchar(20) NOT NULL,
  `applicationDate` varchar(20) NOT NULL,
  `status` varchar(50) NOT NULL,
  `notes` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `reception_assessments`
--

CREATE TABLE `reception_assessments` (
  `id` int(11) NOT NULL,
  `applicationId` varchar(50) NOT NULL,
  `applicantName` varchar(150) NOT NULL,
  `assessmentDate` varchar(20) NOT NULL,
  `notes` text NOT NULL,
  `result` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `reception_assessments`
--

INSERT INTO `reception_assessments` (`id`, `applicationId`, `applicantName`, `assessmentDate`, `notes`, `result`) VALUES
(1, 'nai', 'tiger the bag', 'unisso akattor', '', 'Not Suitable'),
(2, 'ADM-001', 'Abdul Hamid', '2026-12-31', 'do it letter', 'Further Assessment');

-- --------------------------------------------------------

--
-- Table structure for table `reception_documents`
--

CREATE TABLE `reception_documents` (
  `id` int(11) NOT NULL,
  `applicationId` varchar(50) NOT NULL,
  `applicantName` varchar(150) NOT NULL,
  `documentName` varchar(200) NOT NULL,
  `status` varchar(50) NOT NULL,
  `date` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `reception_documents`
--

INSERT INTO `reception_documents` (`id`, `applicationId`, `applicantName`, `documentName`, `status`, `date`) VALUES
(1, 'ADM-001', 'Rahim Uddin', 'National ID Card', 'Pending', '2026-12-29'),
(2, 'ADM-001', 'Abdul Hamid', 'national id copy', 'Pending', '2026-12-29');

-- --------------------------------------------------------

--
-- Table structure for table `rooms`
--

CREATE TABLE `rooms` (
  `id` int(11) NOT NULL,
  `roomNumber` varchar(50) NOT NULL,
  `roomType` varchar(100) NOT NULL,
  `floor` varchar(50) NOT NULL,
  `capacity` int(11) NOT NULL,
  `occupied` int(11) NOT NULL,
  `status` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `visitors`
--

CREATE TABLE `visitors` (
  `id` int(11) NOT NULL,
  `visitorId` varchar(50) NOT NULL,
  `name` varchar(150) NOT NULL,
  `email` varchar(150) NOT NULL,
  `phone` varchar(30) NOT NULL,
  `resident` varchar(150) NOT NULL,
  `relationship` varchar(50) NOT NULL,
  `visitDate` varchar(20) NOT NULL,
  `visitTime` varchar(20) NOT NULL,
  `purpose` varchar(255) NOT NULL,
  `status` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admissions`
--
ALTER TABLE `admissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_admissions_applicationId` (`applicationId`),
  ADD KEY `ix_admissions_id` (`id`);

--
-- Indexes for table `reception_assessments`
--
ALTER TABLE `reception_assessments`
  ADD PRIMARY KEY (`id`),
  ADD KEY `ix_reception_assessments_id` (`id`),
  ADD KEY `ix_reception_assessments_applicationId` (`applicationId`);

--
-- Indexes for table `reception_documents`
--
ALTER TABLE `reception_documents`
  ADD PRIMARY KEY (`id`),
  ADD KEY `ix_reception_documents_id` (`id`),
  ADD KEY `ix_reception_documents_applicationId` (`applicationId`);

--
-- Indexes for table `rooms`
--
ALTER TABLE `rooms`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_rooms_roomNumber` (`roomNumber`),
  ADD KEY `ix_rooms_id` (`id`);

--
-- Indexes for table `visitors`
--
ALTER TABLE `visitors`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_visitors_visitorId` (`visitorId`),
  ADD KEY `ix_visitors_id` (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admissions`
--
ALTER TABLE `admissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `reception_assessments`
--
ALTER TABLE `reception_assessments`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `reception_documents`
--
ALTER TABLE `reception_documents`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `rooms`
--
ALTER TABLE `rooms`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `visitors`
--
ALTER TABLE `visitors`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
