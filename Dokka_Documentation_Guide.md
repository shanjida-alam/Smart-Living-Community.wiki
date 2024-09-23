# Dokka Documentation Tool Guide

## Author: Jubaer Ahmad Khan  
**Date:** 15 September, 2024  
---

## 1. Introduction
- **Purpose of the document**: This document provides guidance on installing and using Dokka for generating documentation in Android projects.
- **What is Dokka?**: Dokka is a powerful documentation tool specifically designed for Kotlin and Java projects. It generates documentation from comments written in Javadoc or KDoc, which makes it particularly useful for developers using Android Studio, Java, and XML in their projects. 
In this report, I evaluate Dokka as a potential documentation tool for my project development process using Android Studio.

  **Example**:
  > In our Smart Living Community project, we will use Dokka to generate clear and readable documentation for Java code initally. It will help us quickly understand the structure and usage of different classes and methods in the app.

## 2. Objective
- The objective of using Dokka in our project is to create organized and maintainable documentation that reflects our project's APIs and their use cases, enabling seamless collaboration between teammates.

  **Example**:
  > In our Smart Living Community project, Dokka helps us automatically generate well-structured API documentation. This makes it easier for new team members to understand the project and for existing members to collaborate by referring to up-to-date documentation for different features.

## 3. Installation Guide

### Prerequisites
Before installing Dokka, ensure the following are available:
- Android Studio Koala | 2024.1.1
- `Kotlin DSL (build.gradle.kts)` as build configuration.
- Sucessfully syncing project with gradle files.

### Step-by-Step Installation
1. At first Sync the gradle files with project by navigating `file -> Sync Project with Gradle Files`
![Step1](images/dokka-setup/1.png)
<p align="center"><em>Figure 1.1: Open the project and Sync with gradle files</em></p>

2. Add the Dokka dependency to the project’s module level `build.gradle.kts` file:
    ```gradle
    plugins {
        id("org.jetbrains.dokka") version "1.9.20"
    }

	dependencies {
		dokkaPlugin("org.jetbrains.dokka:android-documentation-plugin:1.9.20")
	}
    ```
    See the below Screenshots for better understanding - <br>
    ![Step2](images/dokka-setup/4.jpg)
    <p align="center"><em>Figure 2.1: Open the project and Sync with gradle files</em></p> <br>

    ![Step3](images/dokka-setup/6.jpg)
    <p align="center"><em>Figure 2.2: Open the project and Sync with gradle files</em></p> <br>
3. Sync the Gradle file from `file -> Sync Project with Gradle Files` to apply changes.
4. Add a `BlankFragment` from `file -> New -> Fragment -> Fragment(Blank)` and select source language as **Kotlin** then click finish. <br>
    See the below Screenshots for better understanding - <br>
    ![Step2](images/dokka-setup/7.jpg)
    <p align="center"><em>Figure 4.1: Adding Kotlin fragment in order to Dokka to be compatible for our project</em></p> <br>
    
    ![Step2](images/dokka-setup/8.jpg)
    <p align="center"><em>Figure 4.2: Select Kotlin as fragment language</em></p> <br>
5. Now at the bottom left corner of the Android Studio, you can find **Terminal**. After clicking it, the terminal will open with the android project directory,
Now type the command - <br>
```./gradlew dokkaHtml ```
    <br>

    See the below Screenshot - <br>
    ![Step2](images/dokka-setup/9.jpg)
    <p align="center"><em>Figure 5.1: HTML Documentation generating command</em></p> <br>

    ![Step2](images/dokka-setup/10.jpg)
    <p align="center"><em>Figure 5.2: HTML Documentation Successfully generated</em></p> <br>
6. You can find the generated HTML Doc in the directory as shown in below screenshot - <br>
    ![Step2](images/dokka-setup/11.jpg)
    <p align="center"><em>Figure 6.1: Open <b>index.html</b> to see the documentation for the project</em></p> <br>
7. After opening index.html file, you can see the documentation file as webpage in your web browser -
    ![Step2](images/dokka-setup/12.jpg)
    <p align="center"><em>Figure 7.1: The Documentation file for Smart Living Community project</em></p> <br>

#### To generate documentation in other formats like Javadoc or Markdown, change the task to:
```bash
./gradlew dokkaJavadoc
./gradlew dokkaMarkdown
```

### Common Installation Issues
- Mismatch Java and Kotlin Version: There can be a mismatch between the Java version and the Kotlin JVM target version in your project.
<br>
##### Quick Fix: 
![Step2](images/dokka-setup/version.png)
<p align="center"><em>Figure: Set <b>jvmTarget</b> and <b>JavaVersion</b> to be same</em></p> <br>


## 5. Pros and Cons of Dokka

### Pros:
- Supports multiple output formats (HTML, Javadoc, Markdown).
- Works with both Kotlin and Java.
- Easily integrates with Gradle and Android Studio.

### Cons:
- Primarily focused on Kotlin, so it might not work as smoothly with Java.
- Some customization options can be tricky and require deeper configuration.

## 6. Why Dokka over Traditional JavaDoc?
- **Java and Kotlin Support**: While Javadoc is primarily designed for Java, Dokka supports both Java and Kotlin projects, making it more versatile for modern Android development.
- **Multiple Formats**: Dokka supports multiple output formats like **HTML, Markdown, and Javadoc**, whereas traditional Javadoc only generates HTML documentation.
- **Customizable Output**: Dokka allows for more customization in documentation generation compared to Javadoc, providing better control over what to include and how to format the output.
- **Seamless Integration**: Dokka integrates easily with Java and Android Studio, making the documentation process smoother in Android development workflows.

## 7. Conclusion
Using Dokka in our project ensures that we maintain clean, well-organized API documentation. This will improve collaboration between teammates and make the project easier to maintain in the long run.


## References
- [https://github.com/Kotlin/dokka](https://github.com/Kotlin/dokka)
- [https://kotlinlang.org/docs/dokka-introduction.html](https://kotlinlang.org/docs/dokka-introduction.html)
- [https://plugins.gradle.org/plugin/org.jetbrains.dokka](https://plugins.gradle.org/plugin/org.jetbrains.dokka)
- [https://www.baeldung.com/kotlin/dokka-documentation-introduction](https://www.baeldung.com/kotlin/dokka-documentation-introduction)
- [https://medium.com/androiddevnotes/how-to-use-dokka-documentation-engine-for-android-gradle-to-generate-kdoc-or-javadoc-comments-2b5f177595ec](https://medium.com/androiddevnotes/how-to-use-dokka-documentation-engine-for-android-gradle-to-generate-kdoc-or-javadoc-comments-2b5f177595ec)
