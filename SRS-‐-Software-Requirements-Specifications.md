# Smart Living Community: <br>Connecting Communities, Simplifying Management
Created by `SH` `SA` `IH` `HT` `TS` `JK`
<br>
_September 2024_
# Table of Contents
<!-- vscode-markdown-toc -->
### 1. [Purpose](#Purpose)
### 2. [Intended Audience](#IntendedAudience)
### 3. [Intended Use](#IntendedUse)
### 4. [Product Scope](#ProductScope)
### 5. [Risk Definition](#RiskDefinition)
### 6. [User Classes and Characteristics](#UserClassesandCharacteristics)
### 7. [User Needs](#UserNeeds)
### 8. [Operating Environment](#OperatingEnvironment)
### 9. [Constraints](#Constraints)
### 10. [Assumptions](#Assumptions)
### 11. [Functional Requirements](#FunctionalRequirements)
### 12. [Non-Functional Requirements](#Non-FunctionalRequirements)
<!-- vscode-markdown-toc-config
	numbering=true
	autoSave=true
	/vscode-markdown-toc-config -->
<!-- /vscode-markdown-toc -->

***
# Chapter 1: Introduction
## <a name='Purpose'></a>1.1 Purpose
This document outlines the software requirements for SmartLiv – A Smart Living
Community, version 1.0. The system is designed to streamline operations within res-
idential communities by providing a unified platform for essential tasks. It focuses
on improving internal management and communication, allowing residents to handle
service requests, make payments for services or management bills, and access commu-
nity amenities. The scope does not include external vendor management or large-scale
building maintenance. This Software Requirements Specification (SRS) provides a
comprehensive guide to the system’s features, performance criteria, and responsibilities
for development, implementation, and ongoing maintenance. The goal is to foster a
more connected and organized community environment.
<br>
The system will emphasize user-friendliness and accessibility, ensuring that residents
and committee members can efficiently navigate its features, regardless of technical
expertise. By simplifying day-to-day tasks and enhancing communication, SmartLiv
will contribute to a secure, organized, and connected community. This document offers
a complete overview of what is needed to successfully implement the system, covering
all functional, performance, and maintenance requirements to ensure user adoption and
satisfaction.
##  <a name='IntendedAudience'></a>1.2 Intended Audience
The Software Requirements Specification is intended to address a diverse group of
stakeholders involved in the development and implementation of the SmartLiv Com-
munity Management System. The key stakeholders include:
<br>
- Community Secretary(Administrators): Maintain smart living infrastructure.
- Business Analysts (BAs): Analyze needs and market potential.
- Project Manager (PMs): Oversee project life-cycle to ensure development.
- Developers: Develop and integrate smart living technologies.
- QA/QC Engineers : Ensure smart systems’ quality.
- Users (Residents, Managers, Security Guard, Secretary): Utilize smart
  systems for convenience.
- Stakeholders (Leadership, Sales, Marketing): Promote the Smart Living
  Community product.
- Testers: Validate functionalities of smart systems.
- Investors: Gain potential for the Smart Living Community.

By tailoring information to each group’s specific needs, the SRS aims to ensure a
unified approach among the various stakeholders involved in the development and
management of **SmartLiv - A Smart Living Community**.

##  <a name='IntendedUse'></a>1.3 Intended Use
Now that we know who our audience is, let's discuss how they can use the SRS for Smart Living
Community System to better understand.
###  <a name='CommunitySecretaryAdministrators'></a>1.3.1 Community Secretary (Administrators)
- The SRS will give them a clear understanding of what's required, how to set it up, and
  what tasks they'll need to perform to ensure smooth operations. This includes things like
  managing resident services, monitoring security, tracking payments, organizing events,
  and handling maintenance requests. Basically, they’ll make sure the whole system works
  well for the community.
###  <a name='BusinessAnalystsBAs'></a>1.3.2 Business Analysts(BAs)
- BAs play a crucial role between community needs and system requirements. They can
  understand the community needs and wants from the system and translate them into
  functional requirements.
- The SRS provides detailed information about community operations, user interactions
  (like residents, managers, and service providers), and functional specifications, helping
  BAs analyze and document how the system should work to meet the community’s needs
  effectively.
###  <a name='ProjectManagersPMs'></a>1.3.3 Project Managers(PMs)
- Project managers use the SRS to get a crystal-clear understanding of what the project is
  all about, what the users need, and what limitations they need to work within.
- They make sure the project stays on track with what users expect from the system.
- They oversee the development process to ensure that everything meets the specified
  requirements.
###  <a name='Developers'></a>1.3.4 Developers
- Developers refer to the Smart Living Community system to understand the required
  features, how users will interact with it, and any limitations they need to work with.
- They use the provided functional requirements to build the system features, ensuring
  compliance with the specified constraints.
###  <a name='QAQCEngineers'></a>1.3.5 QA/QC Engineers
- QA and QC engineers use the SRS to validate that the implemented system meets the
  specified quality standards, ensuring that it is reliable, efficient, and meets the needs of
  the community.
- They use the system’s requirements to check that its performance meets the standards,
  like response times, data accuracy, and system availability.
###  <a name='UsersResidentsSecretaryManagersSecurityManager'></a>1.3.6 Users (Residents, Secretary, Managers, Security Manager)
- For users of the system, including Residents,Secretary, Managers, and Security
  Managers, their interaction with the system primarily occurs through the functional
  requirements that they need to achieve their goals and objectives
###  <a name='StakeholdersLeadershipSalesMarketing'></a>1.3.7 Stakeholders (Leadership, Sales, Marketing)
- Stakeholders, including marketers, sales teams, and customer support, refer to the SRS
  to get a deep understanding of the system. This helps them to understand the product
  scope, identify the target user classes, and understand the system characteristics.
- By referencing the SRS, they can develop targeted marketing strategies and
  communicate the product effectively.
###  <a name='Testers'></a>1.3.8 Testers
- Testers use SRS to set test scenarios that really put the system to the test. They want to
  make sure the system works like it should and meets all the functional and
  non-functional requirements.
- They validate system behavior and provide feedback to developers to improve the
  system quality.
###  <a name='Investors'></a>1.3.9 Investors
- Investors want to see if the system is a good investment, and they are interested in
  getting a clear idea of the project’s scope, potential returns, and any risks involved to
  make smart decisions.
- By providing a detailed and comprehensive overview of the system, the SRS helps
  investors make smart investment decisions and supports the project's success.

##  <a name='ProductScope'></a>1.4 Product Scope
The SmartLiv system acts as an integrated platform where residents can manage their
day-to-day community interactions. It allows them to submit service requests, make
payments for services or management bills, and access community amenities.

### 1.4.1 Purpose
The system is designed to digitalize and simplify management and communication
within residential communities. It introduces the residents and the apartment authority
members to an integrated platform, where the residents can share their concerns and
service requirements in an easy and simple way to the apartment managerial bodies,
and by receiving proper solution and priority, every resident can live in the apartment
ensuring a secured environment.
### 1.4.2 Benefits and Objectives
- Easy service request: It allows easy submission, tracking, and management of
  service and maintenance requests. And ensures efficient routing of requests to
  service providers.
- An all-in-one platform: It has a centralized platform for residents to receive
  emergency alerts, announcements, updates, to perform monetary transactions
  online, and to submit complaints and feedback to the management team.
- Easy request for amenities and event organizing: It provides a simplified and
  user-friendly process for residents to request and get approved for amenities and
  to register for community events.
- Efficient committee management: It ensures a properly functional committee
  management system that handles requests communicates with service providers,
  posts necessary announcements, and organizes a community meeting.
- Centralized security alerts and monitoring: It has an integrated system for
  responding to security alerts, trespassing notifications and monitoring guest logs
  and surveillance footage.
- Safe and easy access to necessary document storage: It introduces to a
  centralized and secured storage for personnel records and important documents
  which is accessible to residents and management team members as needed.
### 1.4.3 Alignment with Corporate Goals
The system helps with the goals of enhancing customer satisfaction through increased
convenience and faster service delivery. It also helps in cutting costs of property
management by reducing manual workload. And securing online rent payment and
easy service requests and proper management lead to timely payments and a better
experience for the residents. This ultimately helps to keep the residents happy and also
reduces vacancies in the apartment.
### 1.4.4 Relating to Business Strategy
Creating this system leads us to enhance how we manage apartment services. We are
making it simpler for the residents to handle requests, payments and emergencies,
which is very important. This helps us stand out by offering a modern and efficient
way to manage the apartment digitally and improve the resident experience.
##  1.5 Risk Definition
The Need for Risk definitions in perspective that users (residents and service providers
alike) can disregard platform rules, neighborhood norms, or privacy restrictions,
according to the Software Requirement Specification. Because of this violation,
incidents may be reported to managers, which would interfere with everyone’s desired
user experience and possibly compromise the Smart Living Community platform’s
overall efficacy.

***
# Chapter 2: Overall Description
In this Smart Living Community System, user class can be distinguished to meet
the specific roles and needs of residents, secretary, manager, security manager.
##  6. <a name='UserClassesandCharacteristics'></a>2.1 User Classes and Characteristics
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
##  8. <a name='OperatingEnvironment'></a>2.3 Operating Environment
##  9. <a name='Constraints'></a>2.4 Constraints
***
##  10. <a name='Assumptions'></a>2.5 Assumptions
***
# Chapter 3: Requirements
***
##  11. <a name='FunctionalRequirements'></a>3.1 Functional Requirements
***
###  11.1.  3.1.1. Register and User Verification
###  11.2.  3.1.2. Login and User Authentication
###  11.3.  3.1.3. Profile Management
###  11.4.  3.1.4. Dashboard
###  11.5.  3.1.5. Service Management
###  11.6.  3.1.6. Service Bill
###  11.7.  3.1.7. Emergency Alerts
###  11.8.  3.1.8. Event Management
###  11.9.  3.1.9. Community Board
###  11.10. 3.1.10. Parking Management
###  11.11. 3.1.11. Security Management
###  11.12. 3.1.12. Issue Express
###  11.13. 3.1.13. Reservation and Booking
###  11.14. 3.1.14. Community Trade
###  11.15. 3.1.15. Directory 

##  12. <a name='Non-FunctionalRequirements'></a>3.2 Non-Functional Requirements
***
