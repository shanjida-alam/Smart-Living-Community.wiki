# Architectural Patterns
## Contents

1. [Architectural Patterns Overview](#architectural-patterns-overview)  

   1.1. [Why We Need Architectural Patterns](#why-we-need-architectural-patterns)  

   1.2. [Types of Architectural Patterns](#types-of-architectural-patterns)  

   1.2.1. [Model-View-Controller (MVC)](#1-model-view-controller-mvc)

   1.2.2. [Model-View-Presenter (MVP)](#2-model-view-presenter-mvp)

   1.2.3. [Model-View-ViewModel (MVVM)](#3-model-view-viewmodel-mvvm)

2. [Why MVVM for LivSmart](#why-mvvm-for-livsmart)  

   2.1. [Cohesion in MVVM](#cohesion)

   2.2. [Coupling in MVVM](#coupling)

6. [Example MVVM Implementation Code](#example-mvvm-implementation-code)  

7. [Why Not Other Patterns?](#why-not-other-patterns)  

   7.1. [Why Not MVC?](#why-not-mvc)  
   
   7.2. [Why Not MVP?](#why-not-mvp)  

8. [References](#references)  

An **architectural pattern** is like a blueprint that helps developers structure a software system in a smart and organized way. It defines the high-level structure of a system, including the arrangement of its components and how they interact with each other to meet specific business needs.

## Why We need Architectural Patterns
Patterns aim to balance cohesion (how closely related and focused the responsibilities of a module are) and coupling (how dependent one module is on another). Strong cohesion and loose coupling are desirable as they make the system easier to maintain and extend.

## Types of Architectural Patterns
Some well-known Architectural Patterns:

### 1. Model-View-Controller (MVC)
**Description:**
- **Model**: Manages the data and business logic of the application. It represents the data structure and communicates with the database or other data sources.
- **View**: Handles the presentation of data to the user. It is the user interface (UI) part that displays data and collects user input.
- **Controller**: Acts as an intermediary between the Model and View. It processes user input from the View, updates the Model accordingly, and sends data back to the View.

**Flow:**
- User interacts with the **View** → **Controller** processes input → **Model** is updated → **View** is updated with new data.

**Example:**
- Web frameworks follow this pattern.

**Key Benefit:**
- Clear separation between UI (View) and business logic (Model), making the system more modular and testable.

---

### 2. Model-View-Presenter (MVP)
**Description:**
- **Model**: Similar to MVC, it represents the data and business logic.
- **View**: Displays data to the user but is passive. It only calls methods provided by the Presenter and waits for data to display.
- **Presenter**: Acts as the middleman between Model and View, similar to the Controller in MVC, but with more control. It retrieves data from the Model, formats it, and sends it to the View. It also handles all UI logic.

**Flow:**
- User interacts with the **View** → **Presenter** processes the interaction and retrieves data from **Model** → **View** is updated by the Presenter.

**Example:**
- Android development often uses this pattern (especially in older designs) for better testability and UI separation.

**Key Benefit:**
- The **View** is very thin (dumb), with almost no logic, and the **Presenter** contains the logic, making it easier to test.

---

### 3. Model-View-ViewModel (MVVM)
**Description:**
- **Model**: Represents the data and business logic, similar to MVC and MVP.
- **View**: Displays the data and provides user interaction, but with a key difference: it binds to the **ViewModel**.
- **ViewModel**: An abstraction of the View, holding the logic for the View. It handles user input and data presentation, but it does not directly reference the View. The **View** and **ViewModel** communicate using **data binding**, where changes in one are automatically reflected in the other.

**Flow:**
- User interacts with the **View** → **ViewModel** is updated through **data binding** → **Model** is updated → Changes in the **Model** are reflected in the **ViewModel** and automatically updated in the **View**.

**Example:**
- WPF (Windows Presentation Foundation) and Xamarin often use this pattern, as do modern Android architectures with tools.

**Key Benefit:**
- Automatic data binding between **View** and **ViewModel** reduces boilerplate code. The **ViewModel** contains no reference to the View, allowing easier unit testing.

---

## Why MVVM for LivSmart:
MVVM (Model-View-ViewModel) is a popular architectural pattern used in Android development, particularly with modern frameworks, because it separates the business logic from the user interface (UI) to make the application easier to maintain, test, and extend.

MVVM (Model-View-ViewModel) is an ideal architectural pattern for the Liv Smart project due to its ability to separate the business logic from the user interface (UI), making the app more maintainable, scalable, and easier to test. In an application like Liv Smart, where users interact with various data sources (e.g., smart devices, user accounts, notifications, etc.), this separation ensures that changes in one layer do not affect the other layers.

When we say that MVVM separates business logic from the user interface (UI), it means that the parts of our application that handle the core functionality (like fetching and processing data, applying business rules) are kept completely separate from the parts that handle how things look and interact with the user (buttons, text fields, etc.).

1. **Model (Business Logic)**: In Liv Smart, the Model layer will be responsible for managing data sources, like fetching device data from a remote server, storing user preferences, or handling notifications. This data layer is isolated from the UI, meaning any changes in the way data is fetched or stored won’t affect the user interface.
2. **View (UI)**: The UI in Liv Smart will display the data to the user, such as showing device statuses or user notifications, and handle user interactions (like turning devices on/off or adjusting settings). The View is purely concerned with how the data looks and doesn’t need to worry about where the data comes from.
3. **ViewModel (Mediator)**: The ViewModel connects the Model and the View by managing the data flow and preparing it for the UI. In Liv Smart, the ViewModel will be responsible for fetching device data, transforming it into a format that can be displayed by the View, and responding to user interactions.

With MVVM, each component (Model, ViewModel, and View) has a single, clearly defined responsibility:

### Cohesion:
- **Model**: This layer is responsible only for managing the data and business logic of the application. It handles fetching, storing, and processing data (e.g., from an API, database, etc.), keeping the data-related logic cohesive and separate from other concerns.
- **ViewModel**: The ViewModel’s role is solely to manage the interaction between the Model and the View. It exposes data from the Model in a way the View can consume and manages the app’s UI-related state without directly interacting with the View itself.
- **View**: The View (often an Activity or Fragment) is responsible only for displaying the data and responding to user inputs (e.g., buttons, lists).

### Coupling:
- **Loose Coupling Between View and ViewModel**: The ViewModel does not have direct knowledge of the View. The View simply observes data changes in the ViewModel (using **LiveData** or **StateFlow**), and any updates are reflected automatically in the UI. If you need to modify the UI (for instance, changing a RecyclerView layout), it doesn’t require any changes to the ViewModel or business logic. Similarly, any logic changes in the ViewModel do not impact the View’s structure. This loose coupling makes the system easier to modify and extend.
- **Loose Coupling Between ViewModel and Model**: The ViewModel retrieves data from the Model but doesn’t depend on how the data is fetched or stored. You can switch from a REST API to a local database without changing the ViewModel’s logic. This separation ensures that data-related changes (like switching data sources) don’t affect how the app’s state is managed in the ViewModel.

---
## Example MVVM Implementation Code:

### 1. **Model Layer** (Handles the data)

```java
// User.java (Model)
public class User {
    private String name;
    private String email;

    // Constructor
    public User(String name, String email) {
        this.name = name;
        this.email = email;
    }

    // Getters
    public String getName() {
        return name;
    }

    public String getEmail() {
        return email;
    }
}
```
2. Repository (Responsible for providing data, could be from API or database)
```java
// UserRepository.java
import androidx.lifecycle.MutableLiveData;

import java.util.ArrayList;
import java.util.List;

public class UserRepository {

    private List<User> userList = new ArrayList<>();

    public UserRepository() {
        // Sample data
        userList.add(new User("John Doe", "john.doe@example.com"));
        userList.add(new User("Jane Smith", "jane.smith@example.com"));
    }

    public MutableLiveData<List<User>> getUsers() {
        MutableLiveData<List<User>> usersLiveData = new MutableLiveData<>();
        usersLiveData.setValue(userList); // Setting the sample data in LiveData
        return usersLiveData;
    }
}
```
3. ViewModel Layer (Handles business logic and exposes data to the UI)
```java
// UserViewModel.java
import androidx.lifecycle.LiveData;
import androidx.lifecycle.MutableLiveData;
import androidx.lifecycle.ViewModel;

import java.util.List;

public class UserViewModel extends ViewModel {

    private final UserRepository userRepository;
    private final MutableLiveData<List<User>> usersLiveData;

    public UserViewModel() {
        userRepository = new UserRepository();
        usersLiveData = userRepository.getUsers();
    }

    public LiveData<List<User>> getUsersLiveData() {
        return usersLiveData;
    }
}
```
4.View Layer (Activity) (UI observing the ViewModel)
```java
// MainActivity.java
import android.os.Bundle;
import androidx.appcompat.app.AppCompatActivity;
import androidx.lifecycle.Observer;
import androidx.lifecycle.ViewModelProvider;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

import java.util.List;

public class MainActivity extends AppCompatActivity {

    private UserViewModel userViewModel;
    private RecyclerView recyclerView;
    private UserAdapter userAdapter;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        recyclerView = findViewById(R.id.recyclerView);
        recyclerView.setLayoutManager(new LinearLayoutManager(this));

        userAdapter = new UserAdapter();
        recyclerView.setAdapter(userAdapter);

        // ViewModel initialization
        userViewModel = new ViewModelProvider(this).get(UserViewModel.class);

        // Observe the data and update the UI
        userViewModel.getUsersLiveData().observe(this, new Observer<List<User>>() {
            @Override
            public void onChanged(List<User> users) {
                // Update the UI when the data changes
                userAdapter.setUserList(users);
            }
        });
    }
}
```
5. RecyclerView Adapter (For displaying the list of users)
```java
// UserAdapter.java
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.recyclerview.widget.RecyclerView;

import java.util.List;

public class UserAdapter extends RecyclerView.Adapter<UserAdapter.UserViewHolder> {

    private List<User> userList;

    public void setUserList(List<User> users) {
        this.userList = users;
        notifyDataSetChanged(); // Notify the RecyclerView that data has changed
    }

    @NonNull
    @Override
    public UserViewHolder onCreateViewHolder(@NonNull ViewGroup parent, int viewType) {
        View view = LayoutInflater.from(parent.getContext())
                .inflate(android.R.layout.simple_list_item_2, parent, false);
        return new UserViewHolder(view);
    }

    @Override
    public void onBindViewHolder(@NonNull UserViewHolder holder, int position) {
        User user = userList.get(position);
        holder.nameTextView.setText(user.getName());
        holder.emailTextView.setText(user.getEmail());
    }

    @Override
    public int getItemCount() {
        return userList == null ? 0 : userList.size();
    }

    static class UserViewHolder extends RecyclerView.ViewHolder {
        TextView nameTextView, emailTextView;

        public UserViewHolder(@NonNull View itemView) {
            super(itemView);
            nameTextView = itemView.findViewById(android.R.id.text1);
            emailTextView = itemView.findViewById(android.R.id.text2);
        }
    }
}
```
6. XML Layout
```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/recyclerView"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:layout_margin="16dp"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent" />
</androidx.constraintlayout.widget.ConstraintLayout>
```
---
# Why Not Other Patterns?

## 1. Why Not MVC (Model-View-Controller)

**MVC (Model-View-Controller)** is a common architectural pattern, but here’s why it may not be ideal for **Liv Smart**:

### Tight Coupling Between Components
- In **MVC**, the Controller is tightly coupled to both the **View** and **Model**, making it harder to maintain and scale as the app grows. This tight coupling can become problematic for complex apps like **Liv Smart**.

### Harder to Test
- **MVC**’s **Controller** handles both input and business logic, which can make unit testing more difficult, especially when compared to the clean separation offered by **MVVM**.

### Lack of Flexibility
- **MVC** doesn’t handle lifecycle events and resource management as efficiently as **MVVM**. For mobile apps like **Liv Smart**, which require proper lifecycle management, **MVC** would make things unnecessarily complicated.

---

## 2. Why Not MVP (Model-View-Presenter)

**MVP (Model-View-Presenter)** improves upon **MVC**, but it also has limitations:

### Passive View & Overloaded Presenter
- In **MVP**, the **Presenter** does the heavy lifting by handling the UI logic, which can result in bloated and hard-to-maintain Presenters as the app grows. For an app like **Liv Smart** with potentially many UI components, this can lead to overly complicated code.

### Less Efficient Data Binding
- Unlike **MVVM**, **MVP** requires the **Presenter** to manually update the View, increasing boilerplate code and reducing efficiency. **MVVM**’s automatic **data binding** is a better solution for **Liv Smart**, which may have frequent updates (e.g., smart device status).

### Lifecycle Management
- **MVP** lacks the inherent support for handling Android lifecycle events. In **MVVM**, **ViewModels** are lifecycle-aware, making them a better fit for **Liv Smart** where background processing and UI updates need to be managed efficiently.

---


## References:
1. [YouTube: Introduction to MVVM Architecture Pattern](https://www.youtube.com/watch?v=h-_LPuf2I7w)
2. [GeeksForGeeks: MVVM Architecture Pattern in Android](https://www.geeksforgeeks.org/mvvm-model-view-viewmodel-architecture-pattern-in-android/)
3. [MVVM Architectural Pattern in Android](https://medium.com/@mohammedkhudair57/mvvm-architectural-pattern-in-android-617b12537d4c)
4. ChatGPT, OpenAI, 2024.