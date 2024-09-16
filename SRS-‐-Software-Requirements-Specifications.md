# Smart Living Community: Connecting Communities, Simplifying Management
***
# Table of Contents
<!-- vscode-markdown-toc -->
* 1. [Purpose](#Purpose)
* 2. [Intended Audience](#IntendedAudience)
* 3. [Intended Use](#IntendedUse)
	<!-- * 3.1. [1.3.1 Community Secretary (Administrators)](#CommunitySecretaryAdministrators)
	* 3.2. [1.3.2 Business Analysts(BAs)](#BusinessAnalystsBAs)
	* 3.3. [1.3.3 Project Managers(PMs)](#ProjectManagersPMs)
	* 3.4. [1.3.4 Developers](#Developers)
	* 3.5. [1.3.5 QA/QC Engineers](#QAQCEngineers)
	* 3.6. [1.3.6 Users (Residents, Secretary, Managers, Security Manager)](#UsersResidentsSecretaryManagersSecurityManager)
	* 3.7. [1.3.7 Stakeholders (Leadership, Sales, Marketing)](#StakeholdersLeadershipSalesMarketing)
	* 3.8. [1.3.8 Testers](#Testers)
	* 3.9. [1.3.9 Investors](#Investors) -->
* 4. [Product Scope](#ProductScope)
* 5. [Risk Definition](#RiskDefinition)
* 6. [User Classes and Characteristics](#UserClassesandCharacteristics)
	<!-- * 6.1. [2.1.1 User Class: Residents](#UserClass:Residents)
		* 6.1.1. [Characteristics](#Characteristics)
	* 6.2. [2.1.2 User Class: Secretary](#UserClass:Secretary)
		* 6.2.1. [Characteristics](#Characteristics-1)
	* 6.3. [2.1.3 User Class: Manager](#UserClass:Manager)
		* 6.3.1. [Characteristics](#Characteristics-1)
	* 6.4. [2.1.4 User Class: Security Manager](#UserClass:SecurityManager)
		* 6.4.1. [Characteristics](#Characteristics-1) -->
* 7. [User Needs](#UserNeeds)
* 8. [Operating Environment](#OperatingEnvironment)
* 9. [Constraints](#Constraints)
* 10. [Assumptions](#Assumptions)
* 11. [Functional Requirements](#FunctionalRequirements)
	<!-- * 11.1. [3.1.1. User Registration](#UserRegistration)
	* 11.2. [3.1.2. Login](#Login)
	* 11.3. [3.1.3. Profile Management](#ProfileManagement)
	* 11.4. [3.1.4. Service Management](#ServiceManagement)
	* 11.5. [3.1.5. Payment](#Payment)
	* 11.6. [3.1.6. Amenity Reservation and Booking](#AmenityReservationandBooking)
	* 11.7. [3.1.7. Event Management](#EventManagement)
	* 11.8. [3.1.8. Security Management](#SecurityManagement)
	* 11.9. [3.1.9. Parking Registration](#ParkingRegistration)
	* 11.10. [3.1.10. Dashboard](#Dashboard)
	* 11.11. [3.1.11. Complaint and Feedback](#ComplaintandFeedback)
	* 11.12. [3.1.12. Emergency Alert](#EmergencyAlert)
	* 11.13. [3.1.13. Notice Platform(Community Bulletin)](#NoticePlatformCommunityBulletin)
	* 11.14. [3.1.14. Community Marketplace](#CommunityMarketplace)
	* 11.15. [3.1.15. Directory](#Directory) -->
* 12. [3.2 Non-Functional Requirements](#Non-FunctionalRequirements)

<!-- vscode-markdown-toc-config
	numbering=true
	autoSave=true
	/vscode-markdown-toc-config -->
<!-- /vscode-markdown-toc -->

Created by `SH` `SA` `IH` `HT` `TS` `JK`
<br>
_September 2024_
# Chapter 1: Introduction
***
##  1. <a name='Purpose'></a>1.1 Purpose
***
##  2. <a name='IntendedAudience'></a>1.2 Intended Audience
***

##  3. <a name='IntendedUse'></a>1.3 Intended Use
***
Now that we know who our audience is, let's discuss how they can use the SRS for Smart Living
Community System to better understand.
###  3.1. <a name='CommunitySecretaryAdministrators'></a>1.3.1 Community Secretary (Administrators)
- The SRS will give them a clear understanding of what's required, how to set it up, and
  what tasks they'll need to perform to ensure smooth operations. This includes things like
  managing resident services, monitoring security, tracking payments, organizing events,
  and handling maintenance requests. Basically, they’ll make sure the whole system works
  well for the community.
###  3.2. <a name='BusinessAnalystsBAs'></a>1.3.2 Business Analysts(BAs)
- BAs play a crucial role between community needs and system requirements. They can
  understand the community needs and wants from the system and translate them into
  functional requirements.
- The SRS provides detailed information about community operations, user interactions
  (like residents, managers, and service providers), and functional specifications, helping
  BAs analyze and document how the system should work to meet the community’s needs
  effectively.
###  3.3. <a name='ProjectManagersPMs'></a>1.3.3 Project Managers(PMs)
- Project managers use the SRS to get a crystal-clear understanding of what the project is
  all about, what the users need, and what limitations they need to work within.
- They make sure the project stays on track with what users expect from the system.
- They oversee the development process to ensure that everything meets the specified
  requirements.
###  3.4. <a name='Developers'></a>1.3.4 Developers
- Developers refer to the Smart Living Community system to understand the required
  features, how users will interact with it, and any limitations they need to work with.
- They use the provided functional requirements to build the system features, ensuring
  compliance with the specified constraints.
###  3.5. <a name='QAQCEngineers'></a>1.3.5 QA/QC Engineers
- QA and QC engineers use the SRS to validate that the implemented system meets the
  specified quality standards, ensuring that it is reliable, efficient, and meets the needs of
  the community.
- They use the system’s requirements to check that its performance meets the standards,
  like response times, data accuracy, and system availability.
###  3.6. <a name='UsersResidentsSecretaryManagersSecurityManager'></a>1.3.6 Users (Residents, Secretary, Managers, Security Manager)
- For users of the system, including Residents,Secretary, Managers, and Security
  Managers, their interaction with the system primarily occurs through the functional
  requirements that they need to achieve their goals and objectives
###  3.7. <a name='StakeholdersLeadershipSalesMarketing'></a>1.3.7 Stakeholders (Leadership, Sales, Marketing)
- Stakeholders, including marketers, sales teams, and customer support, refer to the SRS
  to get a deep understanding of the system. This helps them to understand the product
  scope, identify the target user classes, and understand the system characteristics.
- By referencing the SRS, they can develop targeted marketing strategies and
  communicate the product effectively.
###  3.8. <a name='Testers'></a>1.3.8 Testers
- Testers use SRS to set test scenarios that really put the system to the test. They want to
  make sure the system works like it should and meets all the functional and
  non-functional requirements.
- They validate system behavior and provide feedback to developers to improve the
  system quality.
###  3.9. <a name='Investors'></a>1.3.9 Investors
- Investors want to see if the system is a good investment, and they are interested in
  getting a clear idea of the project’s scope, potential returns, and any risks involved to
  make smart decisions.
- By providing a detailed and comprehensive overview of the system, the SRS helps
  investors make smart investment decisions and supports the project's success.

##  4. <a name='ProductScope'></a>1.4 Product Scopee
***
##  5. <a name='RiskDefinition'></a>1.5 Risk Definition
***

# Chapter 2: Overall Description
***
In this Smart Living Community System, user class can be distinguished to meet
the specific roles and needs of residents, secretary, manager, security manager.
##  6. <a name='UserClassesandCharacteristics'></a>2.1 User Classes and Characteristics
***
###  6.1. <a name='UserClass:Residents'></a>2.1.1 User Class: Residents 
####  6.1.1. <a name='Characteristics'></a>Characteristics
- Residents actively use this system to interact with the community services.  
- They are requesting the service when they need it.  
- They can pay the service fee using the online payment system that includes 
  our platform.  
- They have access to view and update their profile information.  
- They can view the emergency alerts and community announcements.  
- They should be notified of upcoming events and also be able to view the past 
  and upcoming event details, including the attendee list.  
- They can submit the complaint and feedback about the community services.  
- They have access to view the dashboard for seeing their service status and 
  monthly update.  
- They have viewed the directory to connect with their neighbors.  
###  6.2. <a name='UserClass:Secretary'></a>2.1.2 User Class: Secretary
####  6.2.1. <a name='Characteristics-1'></a>Characteristics
- The secretary actively monitors the whole system.  
- They have access to view the resident information, create and manage 
  events, and post and update notices.  
- They can send notifications and reminders to residents about events 
  and community news.  
- They have access to the security management system to monitor the 
  security of the system.  
- They have viewed the dashboard to analyze the situation of the entire 
  system and track the status of the community services.  
- They have viewed the directory to connect with their residents and 
  security manager. 
###  6.3. <a name='UserClass:Manager'></a>2.1.3 User Class: Manager
####  6.3.1. <a name='Characteristics-1'></a>Characteristics
- Manager overseeing the entire community's operations, focusing on both 
  financial and operational management.  
- They have access to manage the security manager and other staff.  
- They can engage with the residents and respond to their needs.  
- They have viewed the feedback of the residents and replied to them for 
  improving future community services.  
- They have monitored the reservation and booking system, event 
  management system, parking system, and so on, which are including that 
  system.  
- They have viewed the directory to connect with the residents and security 
  manager.  
- They have viewed and edited the notice board to inform the community.  
- They ensure a secure community market place for buying and selling.  
###  6.4. <a name='UserClass:SecurityManager'></a>2.1.4 User Class: Security Manager
####  6.4.1. <a name='Characteristics-1'></a>Characteristics
- A security manager can monitor the entire security system.  
- They have access to control the CCTV cameras and visitor logs.  
- They have coordinated with the manager to control and monitor the event 
  management and parking registration.  
- They use the directory to communicate with the residents, secretary, and 
  managers of the community.  
- They have viewed the notice board to be aware of the entire notice and news 
  of the community.  
- They are notified by the secretary of upcoming events to ensure the security 
  of those events. 
##  7. <a name='UserNeeds'></a>2.2 User Needs
***
##  8. <a name='OperatingEnvironment'></a>2.3 Operating Environment
***
##  9. <a name='Constraints'></a>2.4 Constraints
***
##  10. <a name='Assumptions'></a>2.5 Assumptions
***
# Chapter 3: Requirements
***
##  11. <a name='FunctionalRequirements'></a>3.1 Functional Requirements
***
###  11.1. <a name='UserRegistration'></a>3.1.1. User Registration
###  11.2. <a name='Login'></a>3.1.2. Login
###  11.3. <a name='ProfileManagement'></a>3.1.3. Profile Management
###  11.4. <a name='ServiceManagement'></a>3.1.4. Service Management
###  11.5. <a name='Payment'></a>3.1.5. Payment
###  11.6. <a name='AmenityReservationandBooking'></a>3.1.6. Amenity Reservation and Booking
###  11.7. <a name='EventManagement'></a>3.1.7. Event Management
###  11.8. <a name='SecurityManagement'></a>3.1.8. Security Management
###  11.9. <a name='ParkingRegistration'></a>3.1.9. Parking Registration
###  11.10. <a name='Dashboard'></a>3.1.10. Dashboard
###  11.11. <a name='ComplaintandFeedback'></a>3.1.11. Complaint and Feedback
###  11.12. <a name='EmergencyAlert'></a>3.1.12. Emergency Alert
###  11.13. <a name='NoticePlatformCommunityBulletin'></a>3.1.13. Notice Platform(Community Bulletin)
###  11.14. <a name='CommunityMarketplace'></a>3.1.14. Community Marketplace
###  11.15. <a name='Directory'></a>3.1.15. Directory 

##  12. <a name='Non-FunctionalRequirements'></a>3.2 Non-Functional Requirements
***
