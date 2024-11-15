## **Meeting Notes - 14-11-2024**  

### **Date, Duration, and Location:**  
`14-November-2024` `6:00 PM` `15 Minutes` `Discord Voice Channel`  

### Editor
`Shanjida Alam`

### **Attendees:**  
- **Mst.Solaimi Hamid** (SH)  
- **Shanjida Alam** (SA)  
- **Irtifa Haider** (IH)  
- **Hasneen Tamanna** (HT)  
- **Md.Tanvir Hossain Saon** (TH)  
- **Jubaer Ahmad Khan** (JK)  


## **Daily Scrum Time**  
- **Frequency:** Every 2 days  
- **Time:** 6:00 PM  

## **Scrum Roles**  
- **Scrum Master:** Jubaer Ahmad Khan (JK)  
- **Product Owners:** Shanjida Alam (SA)  
- **Development Team Members:** SH, IH, SA, TH, HT, JK  
 
# Daily Task Progress

| MEMBER(S) | What we did yesterday? | What problems faced? | What will do today? |
|-----------|-----------------------------------------------------|----------------------|----------------------------------------------------------------|
| 1. SH     | 7 test cases complete | Feature is not runnable due to exception handling problem     | Try to solve problem and more test cases|
| 2. SA     | Successfully implemented TDD for the Create Complaint Feature,modified the Complaint Form UI,successfully saved the resident complaints to the database with validation| Encountered issues generating test cases, passing failed test cases, synchronizing data with Firebase    |Generate documentation, open a pull request for CI testing |
| 3. IH     | Worked on TDD implementation for the Bulletin Board feature, completed test cases for **Create Announcement** functionality.| No major blockers, minor problems-setup issues. But Solved Ultimately    |Create Firebase integration issues for data storage, ensure all test cases are passing successfully, perform end-to-end testing to verify proper integration and functionality, validate the display logic in the RecyclerView,add Documenttion |
| 4. HT     | Wrote functions to pass the test case, generated documentation |While writing the functions individually to pass test cases ,forgot to turn on toggle for 1.5 hours| Merge with the main app,generate documentation,push to github |                                          |
| 5. TH     | Implemented TDD for the Security Log feature,successfully implemented all possible test cases after writing them. | Encountered difficulties in generating test cases,faced issues while running test cases.| Enhance the feature if modifications are needed,deepen my understanding of testing.|
| 6. JK     | In the testing package, completed TDD for the following test methods:`bookInstantlyTest`,`bookPermanentTest`,`loadRecentBookings`,`submitParkingRegistration`,`getRegistrationStatus`, after writing all possible test cases for the above methods, the test codes were integrated into the product code, in the product code, the initial implementation was done in the ViewModel class, and then the `ResidentParkingRegistration` was successfully bound to the `ResidentParkingFragment`, In the `ResidentParkingFragment`, implemented four additional sub-fragments that are hosted by the `ResidentParkingFragment`.These sub-fragments are:`ResidentRegisterVehicleFragment`,`ResidentInstantBookingFragment`,`ResidentPermanentBookingFragment`,`RecentBookingFragment`, all sub-fragments were individually implemented with the help of test codes and followed the MVVM pattern.|Encountered dependency injection issues while running the test cases,it was challenging to handle the NoSQL database, such as Firebase, for mocking and stubbing.| Will do Continuous Integration Test for the test class,improve the features for the projects      |

## Notes
- **Maintain a Single Activity with Multiple Fragments**: Ensure the project follows a single-activity structure, with navigation handled through multiple fragments. This approach promotes modularity, easier navigation management, and better alignment with modern Android architecture practices.
