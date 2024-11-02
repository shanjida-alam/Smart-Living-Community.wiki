## **Meeting Notes - 01-11-2024**  

### **Date, Duration, and Location:**  
`01-November-2024` `6:00 PM` `15 Minutes` `Discord Voice Channel`  

### Editor
`Mst.Solaimi Hamid`

### **Attendees:**  
- **Mst.Solaimi Hamid** (SH)  
- **Shanjida Alam** (SA)  
- **Irtifa Haider** (IH)  
- **Hasneen Tamanna** (HT)  
- **Md. Tanvir Hossain Saon** (TH)  
- **Jubaer Ahmad Khan** (JK)  


## **Daily Scrum Time**  
- **Frequency:** Every 2 days  
- **Time:** 6:00 PM  

## **Scrum Roles**  
- **Scrum Master:** Jubaer Ahmad Khan (JK)  
- **Product Owners:** Shanjida Alam (SA)  
- **Development Team Members:** SH, IH, SA, TH, HT, JK  

## **Team Task Progress**  

1. **What did you do yesterday?**
   - Shanjida Alam: 

     * Successfully fetched data from the database and displayed it in the user interface.
     * Implemented the manage profile feature within the navigation component.
     * Generated documentation for the recent updates.
   - Jubaer Ahmad Khan: 
     * Implemented a redirect interface from the **Login Activity** to the **Main Content Activity**.
     * Added a resource template that encompasses various login scenarios for the user, including:
         - Successful login
         - Failed login
         - Login errors due to required permissions.
   - Hasneen Tamanna: 
        * Implemented email authentication for sending unitCodes.
        * Applied registration app to livsmart app on github.
        * Implemented userRole-based registration process.
 
   - Irtifa Haider: 
        * Continued development of the **UploadEventViewModel** and **UpdateEventViewModel** classes by implementing **LiveData** variables to track the status of uploads and updates.
        * Reviewed and documented the **EventRepository** methods for event management, specifically for the **saveEvent**, **deleteEvent**, and **updateEvent** functionalities.
        * Refactored the **AddEventViewModel** and **EventDetailsViewModel** classes, ensuring that all methods align with the MVVM architecture and maintain proper data encapsulation.
        * Added detailed documentation throughout the project to enhance code readability and maintainability.

   - Md. Tanvir Hossain Saon: 
           
       * Implemented the **Secretary Dashboard** and **Security  Officer Dashboard**.
       * Redesigned the user interface for improved user experience.
       * Created documentation to facilitate understanding of the new features.
   - Mst.Solaimi Hamid: 
       * Implemented the **ServiceRequestFragment** for submitting service requests,using `Spinner`.
       * Created the **ServiceRequestModel** class with Firestore annotations for request properties.
       * Developed the **ResidentRequestViewModel** to manage service request submissions and handle Firestore callbacks.
2. **What Issues has been raised??**
   
   - Shanjida Alam: 
     * Encountered challenges while fetching data from the database.
     * Experienced difficulties in updating data within the database.
   - Jubaer Ahmad Khan: 
     * Encountered a runtime error while establishing navigation between activities.

   - Hasneen Tamanna: 
      * Implementing the email authentication properly with correct information.
      * Ensuring correct mail is sent to the correct user according to their role.

   - Irtifa Haider: 
      * Encountered minor issues with dependency configuration and integration with the Firebase backend. Currently addressing these issues and making necessary adjustments to the project setup.
   - Md. Tanvir Hossain Saon: 
       * Encountered challenges with binding the Adapter class to the item XML file.
       * Experienced issues related to Gradle configuration and fetching from GitHub.
      
   - Mst.Solaimi Hamid:
        * Encountered minor issues with **Firestore integration**, particularly around data fetching and error handling during submission.
        * Faced challenges in ensuring data validation before submission.

3. **What will you do today?**
   
   - Shanjida Alam: 
     * Conduct unit testing to ensure the functionality is working as expected.
     * Separate the profile interface based on user roles.
   - Jubaer Ahmad Khan: 
     * Develop a separate login interface for different user roles.
     * Implement data passing from the **Login Activity** to the **Content Activity**.
     * Add a splash screen for enhanced user experience.
     * Conduct unit testing for several functions to ensure robustness.

   - Hasneen Tamanna: 
     * Ensure user can register to the app using one email only.
     * Implement profile image upload functionality.
     * Unit testing for security purpose.

   - Irtifa Haider: 
     * Testing and debugging the **EventRepository** methods to ensure data operations are functioning correctly with Firebase..
   - Md. Tanvir Hossain Saon: 
     * Implement unit tests to ensure the reliability of the dashboards.
     * Write test cases for the unit tests to validate functionality and performance.
   - Mst.Solaimi Hamid:
     * Conduct unit testing on the **ServiceRequestFragment** and **ResidentRequestViewModel** to ensure all functionalities are working as expected.
     * Refine the error handling mechanisms to provide more user-friendly feedback during data submission failures.


## Notes
- **Maintain a Single Activity with Multiple Fragments**: Ensure the project follows a single-activity structure, with navigation handled through multiple fragments. This approach promotes modularity, easier navigation management, and better alignment with modern Android architecture practices.
