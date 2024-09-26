## Contents

1. [Naming Conventions](#naming-conventions)  
   1.1. [Variables](#variables)  
   1.2. [Constants](#constants)  
   1.3. [Functions/Methods](#functionsmethods)  
   1.4. [Classes](#classes)  
   1.5. [XML Elements](#xml-elements)  
   1.6. [Packages](#packages)  

2. [Layout Conventions](#layout-conventions)  
   2.1. [Indentation](#indentation)  
   2.2. [Empty Lines](#empty-lines)  
   2.3. [Braces](#braces)  

3. [Member Order](#member-order)  

4. [Code Comments](#code-comments)  
   4.1. [Inline Comments](#inline-comments)  
   4.2. [Method and Class Comments](#method-and-class-comments)  
   4.3. [XML Layout Comments](#xml-layout-comments)  

5. [Error Handling](#error-handling)  

6. [Code Reusability](#code-reusability)  

---


# Chapter 1  
## Naming Conventions  

### 1.1 Variables  
Use camelCase for variable names.  
Example:  
 ```java
 int userAge;
 ```
**Reason**: The use of capitalization in the middle of the variable helps distinguish individual words. This makes variable names easy to read and consistent with Java’s common practices.  

### 1.2 Constants  
Constants should be written in UPPERCASE_SNAKE_CASE.  
Example:  
 ```java
 final int MAX_SPEED = 120;
 ```
**Reason**: UPPERCASE_SNAKE_CASE makes constants stand out from other elements in the code. Since constants are meant to represent values that don't change, making them easily identifiable helps programmers quickly recognize them.  

### 1.3 Functions/Methods  
Use camelCase for method names.  
Example:  
 ```java
 public void calculateTotal() { ... }
 ```
**Reason**: This helps in naming methods in a way that reflects their actions, keeping your code clean and understandable.  

### 1.4 Classes  
Class names should be written in PascalCase.  
Example:  
 ```java
 public class UserProfile { ... }
 ```
**Reason**: PascalCase improves readability by capitalizing the first letter of each word in the class name. This convention is also a standard practice in Java.  

### 1.5 XML Elements  
Use lowercase and separate words with underscores.  
Example:  
 ```xml
 <user_profile> ... </user_profile>
 ```
**Reason**: Using lowercase with underscores ensures that XML names remain consistent and compatible, avoiding case-sensitivity issues that might arise in different programming languages or systems, like Java. Separating words with underscores makes multi-word names more readable.  

### 1.6 Packages  
Use lowercase names, with no underscores, following the hierarchical naming structure.  
Example:  
 ```java
 package com.example.app;
 ```
**Reason**: This is the standard practice for package names in Java and Android to ensure compatibility across different platforms.  

---

# Chapter 2  
## Layout Conventions  

### 2.1 Indentation  
Use 4 spaces per indentation level. Do not use tabs.  
Example:  
 ```java
 if (condition) {
     executeTask();
 }
 ```
**Reason**: This creates a clear visual hierarchy in code structure, making it easier to follow.  

### 2.2 Empty Lines  
Add an empty line between:  
- Methods  
- Blocks of unrelated code.  
Example:  
 ```java
 public void method1() { ... }  
  
 public void method2() { ... }
 ```
**Reason**: Using empty lines to separate different sections of code improves readability. This also helps to separate different sections of your code.  

### 2.3 Braces  
Always put the opening brace `{` on the same line as the statement.  
Example:  
 ```java
 public class Sample {
     public void method() {
     }
 }
 ```
**Reason**: Placing the opening brace on the same line as the statement makes the code more compact and readable, reducing unnecessary vertical space.  

---

# Chapter 3  
## Member Order  
The member order defines the structure inside a class, ensuring consistency across the codebase.  
**Recommended Order Inside a Class**:  
1. Constants  
2. Variables  
3. Constructors  
4. Methods: Public methods followed by private methods  

**Example**:  
 ```java
 public class Vehicle {
     // Constant
     private static final int MAX_SPEED = 180;

     // Variable
     private int speed;

     // Constructor
     public Vehicle(int speed) {
         this.speed = speed;
     }

     // Public Method
     public int getSpeed() {
         return speed;
     }

     // Private Method
     private void checkSpeed() {
         if (speed > MAX_SPEED) {
             speed = MAX_SPEED;
         }
     }
 }
 ```
**Reason**: This logical order helps in understanding and maintaining the code structure.  

---

# Chapter 4  
## Code Comments  

### 4.1 Inline Comments  
Use inline comments to clarify complex logic.  
Example:  
 ```java
 int total = calculateTotal(); // Total amount calculated based on user input
 ```
**Reason**: Using inline comments highlights why certain decisions were made.  

### 4.2 Method and Class Comments  
Each method/class should have a Javadoc comment to describe its purpose, parameters, and return value (for methods). These comments help developers understand the purpose and behavior of a method or class without needing to read through the entire code. This is especially useful when working on large projects or when multiple developers are involved.  

**Example**:  

In this example, we have a class `Order` with a method `calculateTotal`. The method calculates the total price of an order based on the quantity of an item and the price per item.

```java
/**
 * Represents an order in an e-commerce system.
 * The Order class holds details about the quantity of items and price per item,
 * and it includes a method to calculate the total price.
 */
public class Order {

    // Fields to store quantity and price per item
    private int quantity;
    private double price;

    /**
     * Constructor for the Order class.
     * Initializes an order with the specified quantity and price per item.
     *
     * @param quantity The number of items in the order.
     * @param price The price of a single item.
     */
    public Order(int quantity, double price) {
        this.quantity = quantity;
        this.price = price;
    }

    /**
     * This method calculates the total price for the order.
     * It multiplies the quantity of items by the price of each item.
     *
     * @return The total price for the order.
     */
    public double calculateTotal() {
        return quantity * price;
    }

    /**
     * Gets the quantity of items in the order.
     *
     * @return The quantity of items.
     */
    public int getQuantity() {
        return quantity;
    }

    /**
     * Sets the quantity of items in the order.
     *
     * @param quantity The new quantity of items.
     */
    public void setQuantity(int quantity) {
        this.quantity = quantity;
    }

    /**
     * Gets the price per item.
     *
     * @return The price of a single item.
     */
    public double getPrice() {
        return price;
    }

    /**
     * Sets the price per item.
     *
     * @param price The new price of a single item.
     */
    public void setPrice(double price) {
        this.price = price;
    }
}
```

**Reason**: Providing a high-level overview of what the method/class does makes it much easier for others to understand its functionality without needing to examine the implementation details line by line.  

## 4.3 XML Layout Comments  
Add comments in XML files to explain the section.  
Example:  
 ```xml
 <!-- Layout for the user profile screen -->
 <LinearLayout
     android:orientation="vertical"
     android:layout_width="match_parent"
     android:layout_height="match_parent">
 </LinearLayout>
 ```
**Reason**: This helps in understanding the structure and purpose of different parts of your XML configuration.  

---

# Chapter 5  
## Error Handling  

### Specific Exceptions  
Use specific exceptions rather than catching or throwing generic exceptions.  
Example:  
 ```java
 try {
     FileReader file = new FileReader("data.txt");
 } catch (FileNotFoundException e) {
     e.printStackTrace();
 }
 ```
**Reason**: Using specific exceptions like `IOException`, `SQLException`, or `NullPointerException` provides clear information about what went wrong, making error handling more precise and informative.  

### Avoid Empty Catch Blocks  
Avoid empty catch blocks.  
Example:  
 ```java
 try {
     // code that might throw an exception
 } catch (IOException e) {
     e.printStackTrace(); // Handle the exception
 }
 ```
**Reason**: Avoiding empty catch blocks ensures that errors are either properly handled or logged, preventing silent failures.  

---

# Chapter 6  
## Code Reusability (SOLID Principles)  

The SOLID principles are design principles that make software more understandable, flexible, and maintainable. Here's a brief explanation of each principle with examples to demonstrate how they work in real-world scenarios.

### Single Responsibility Principle (SRP)  
A class should have only one reason to change, meaning that it should have only one job or responsibility. This principle ensures that a class focuses on one specific task, making it easier to maintain and modify.

**Example**:  
A `UserValidator` class is responsible only for validating user inputs, while a `UserManager` class handles user data management.  
```java
// Class responsible for validating user input
public class UserValidator {
    public boolean validateEmail(String email) {
        return email.contains("@");
    }
}

// Class responsible for managing user data
public class UserManager {
    public void addUser(String username, String email) {
        // Code to add user
    }
}
```

### Open/Closed Principle (OCP)  
Software entities (classes, modules, functions) should be open for extension but closed for modification. This means you can extend functionality without changing the existing code.

**Example**:  
Suppose we have a `PaymentProcessor` class, and you want to add new payment methods like `CreditCardPayment` or `PayPalPayment` without modifying the existing class.
```java
// PaymentProcessor is open for extension but closed for modification
public abstract class PaymentProcessor {
    public abstract void processPayment(double amount);
}

// Extending for CreditCard payment
public class CreditCardPayment extends PaymentProcessor {
    @Override
    public void processPayment(double amount) {
        // Logic for processing credit card payment
    }
}

// Extending for PayPal payment
public class PayPalPayment extends PaymentProcessor {
    @Override
    public void processPayment(double amount) {
        // Logic for processing PayPal payment
    }
}
```

### Liskov Substitution Principle (LSP)  
Derived classes should be able to substitute their base classes without affecting the program. This means that objects of a subclass should behave the same way as objects of the base class.

**Example**:  
If `Rectangle` is a base class and `Square` is a subclass, `Square` should be able to replace `Rectangle` without breaking the program.
```java
public class Rectangle {
    protected int width, height;

    public void setWidth(int width) {
        this.width = width;
    }

    public void setHeight(int height) {
        this.height = height;
    }

    public int getArea() {
        return width * height;
    }
}

public class Square extends Rectangle {
    @Override
    public void setWidth(int width) {
        this.width = width;
        this.height = width; // Ensure both sides are equal for a square
    }

    @Override
    public void setHeight(int height) {
        this.height = height;
        this.width = height; // Ensure both sides are equal for a square
    }
}
```

### Interface Segregation Principle (ISP)  
Clients should not be forced to implement interfaces they don't use. Instead of one large interface, it's better to create several smaller, more specific ones.

**Example**:  
Rather than having one large `Worker` interface that forces a class to implement methods it may not need, we can divide it into smaller, specific interfaces.
```java
// Specific interfaces
public interface IWorker {
    void work();
}

public interface IEater {
    void eat();
}

public interface ISleeper {
    void sleep();
}

// Class only implements the interfaces it requires
public class HumanWorker implements IWorker, IEater {
    @Override
    public void work() {
        // Work logic
    }

    @Override
    public void eat() {
        // Eat logic
    }
}
```

### Dependency Inversion Principle (DIP)  
High-level modules should not depend on low-level modules. Both should depend on abstractions (interfaces or abstract classes). This makes the code flexible and decouples it from specific implementations.

**Example**:  
In this example, `OrderService` depends on the `PaymentService` interface, rather than a specific implementation like `PayPalPaymentService`, making the code more flexible.
```java
// Abstraction (interface) for payment service
public interface PaymentService {
    void processPayment(double amount);
}

// High-level class depends on the abstraction (interface)
public class OrderService {
    private PaymentService paymentService;

    public OrderService(PaymentService paymentService) {
        this.paymentService = paymentService;
    }

    public void checkout(double amount) {
        paymentService.processPayment(amount);
    }
}

// Implementation of PaymentService
public class PayPalPaymentService implements PaymentService {
    @Override
    public void processPayment(double amount) {
        // PayPal payment processing logic
    }
}

// Another implementation of PaymentService
public class CreditCardPaymentService implements PaymentService {
    @Override
    public void processPayment(double amount) {
        // Credit card payment processing logic
    }
}
```

In this example, `OrderService` is flexible and can work with any payment service (PayPal, Credit Card, etc.) without needing to be modified.

---

## References

1. [Secure Java URL Encoding and Decoding](https://dev.to/snyk/secure-java-url-encoding-and-decoding-46o0)
2. [Mastering Efficiency: A Guide on How to Write Reusable Java Code](https://medium.com/@muzammilbintauseef/mastering-efficiency-a-guide-on-how-to-write-reusable-java-code-92dd2459ccc4)
3. [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html#s5.2-specific-identifier-names)
4. [Coding Standards and Best Practices](https://www.browserstack.com/guide/coding-standards-best-practices)
5. [OpenAI ChatGPT](https://openai.com/chatgpt)
6. [Java Naming Conventions](https://www.geeksforgeeks.org/java-naming-conventions/)
7. [Using Java Naming Conventions](https://www.thoughtco.com/using-java-naming-conventions-2034199)
8. [Java Code Conventions](https://www.oracle.com/java/technologies/javase/codeconventions-comments.html)
9. [Functional Artifacts Guide](https://docs.oracle.com/cd/E82085_01/150/funtional_artifacts_guide/or-fasg-standards.htm)
10. [Coding Conventions and Guidelines (PDF)](https://github.com/JU-High-Fives/Dhar-Hobe/blob/main/resources/Coding%20Conventions%20and%20Guidelines(1)by_IA.pdf)

## Why Some Conventions Were Not Chosen

For more information on why some conventions were not chosen, please refer to the [**Why Not Us? We Are Not Standard Enough?**](https://www.overleaf.com/project/66e9b6ea61421f67152ba697).
