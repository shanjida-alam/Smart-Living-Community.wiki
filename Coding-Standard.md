# Naming Conventions

## Variables
Use camelCase for variable names.  
*Example:*  
![Variable Example](images/CodingStandard/v1.PNG)  
**Reason:** The use of capitalization in the middle of the variable helps distinguish individual words. This makes variable names easy to read and consistent with Java’s common practices.

## Constants
Constants should be written in `UPPERCASE_SNAKE_CASE`.  
*Example:*  
![Constant Example](images/CodingStandard/c1.PNG)  
**Reason:** `UPPERCASE_SNAKE_CASE` makes constants stand out from other elements in the code. Since constants are meant to represent values that don't change, making them easily identifiable helps programmers quickly recognize them.

## Functions/Methods
Use camelCase for method names.  
*Example:*  
![Method Example](images/CodingStandard/f1.PNG)  
**Reason:** This helps in naming methods in a way that reflects their actions, keeping your code clean and understandable.

## Classes
Class names should be written in PascalCase.  
*Example:*  
![Class Example](images/CodingStandard/cl1.PNG)  
**Reason:** PascalCase improves readability by capitalizing the first letter of each word in the class name. This convention is also a standard practice in Java.

## XML Elements
Use lowercase and separate words with underscores.  
*Example:*  
![XML Example](images/CodingStandard/x1.PNG)  
**Reason:** Using lowercase with underscores ensures that XML names remain consistent and compatible, avoiding case-sensitivity issues that might arise in different programming languages or systems, like Java. Separating words with underscores makes multi-word names more readable.

## Packages
Use lowercase names, with no underscores, following the hierarchical naming structure.  
*Example:*  
![Package Example](images/CodingStandard/p1.PNG)  
**Reason:** This is the standard practice for package names in Java and Android to ensure compatibility across different platforms.

# Layout Conventions

## Indentation
Use 4 spaces per indentation level. Do not use tabs.  
*Example:*  
![Indentation Example](images/CodingStandard/i1.PNG)  
**Reason:** This creates a clear visual hierarchy in code structutr, making it easier to follow.

## Empty Lines
Add an empty line between:
- Methods
- Blocks of unrelated code  
*Example:*  
![Empty Lines Example](images/CodingStandard/em1.PNG)  
**Reason:** Using empty lines to separate different sections of code improves readability. This also helps to separate different sections of your code.

## Braces
Always put the opening brace `{` on the same line as the statement.  
*Example:*  
![Braces Example](images/CodingStandard/B1.PNG)  
**Reason:** Placing the opening brace on the same line as the statement makes the code more compact and readable, reducing unnecessary vertical space.

# Member Order

The member order defines the structure inside a class, ensuring consistency across the codebase.  
**Recommended Order Inside a Class:**
1. Constants
2. Variables
3. Constructors
4. Methods: Public methods, followed by private methods  
*Example:*  
![Member Order Example](images/CodingStandard/m1.PNG)  
**Reason:** This ordering follows a natural top-down structure. Constants provide class-level information, fields represent the object's state, constructors initialize the state, and methods define the behavior of the class. This logical order helps in understanding and maintaining the code structure.

# Code Comments

## Inline Comments
Use inline comments to clarify complex logic.  
*Example:*  
![Inline Comments Example](images/CodingStandard/in1.PNG)  
**Reason:** Using inline comments highlights why certain decisions were made.

## Method and Class Comments
Each method/class should have a Javadoc comment to describe its purpose, parameters, and return value (for methods).  
*Example:*  
![Method and Class Comments Example](images/CodingStandard/mcm1.PNG)  
**Reason:** Even if the code is well-written, the purpose of a method/class and their behavior/functionality may not always be immediately clear from just the code itself. By providing a high-level overview of what the method/class does, you make it much easier for others to understand the method’s functionality without needing to examine its implementation details line by line.

## XML Layout Comments
Add comments in XML files to explain the section.  
*Example:*  
![XML Layout Comments Example](images/CodingStandard/xc.PNG)  
**Reason:** This helps in understanding the structure and purpose of different parts of your XML configuration.

# Error Handling

- Use specific exceptions rather than catching or throwing generic exceptions.  
  *Example:*  
  ![Error Handling Example](images/CodingStandard/e1.PNG)  
  **Reason:** Using specific exceptions like `IOException`, `SQLException`, or `NullPointerException` provides clear information about what went wrong making error handling more precise and informative.

- Avoid empty catch blocks.  
  *Example:*  
  ![Error Handling Example](images/CodingStandard/e2.PNG)  
  **Reason:** Avoiding empty catch blocks ensures that errors are either properly handled or logged, preventing silent failures.

# Code Reusability

- DRY (Don't Repeat Yourself)  
  **Reason:** Avoid duplicating code by abstracting common logic into reusable methods or classes. This keeps codebase clean and maintainable.

- Use interfaces and abstract classes.  
  **Reason:** It helps define shared behavior and promotes polymorphism.  This allows you to write more flexible and reusable code.
  ![Code Reusability Example](images/CodingStandard/pl.PNG)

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

For more information on why some conventions were not chosen, please refer to the [{\textbf{Why Not Us? We Are Not Standard Enough?}}](https://www.overleaf.com/project/66e9b6ea61421f67152ba697).
