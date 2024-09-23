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
1. At first Sync the gradle files with the project.
![Step1](images/dokka-setup/1.jpg)![Step2](images/dokka-setup/3.jpg)
<p align="center"><em>Figure: </em></p>
1. Add the Dokka dependency to the project’s module level `build.gradle.kts` file:
    ```gradle
    plugins {
        id("org.jetbrains.dokka") version "1.9.20"
    }
	dependencies {
		dokkaPlugin("org.jetbrains.dokka:android-documentation-plugin:1.9.20")
	}
    ```
2. Sync the Gradle file from `file -> Sync Project with Gradle Files` to apply changes.
3. Add a `BlankFragment` from `file -> New -> Fragment -> Fragment(Blank)` and select source language as **Kotlin** then click finish.

### Common Installation Issues
- Mismatch Java and Kotlin Version: There can be a mismatch between the Java version and the Kotlin JVM target version in your project.
Fix: 
- Missing plugins or wrong Gradle version: Make sure that you’re using compatible Gradle and Kotlin versions as per the Dokka documentation.

## 4. Working Process

### How to Use Dokka
- To generate documentation after installation, run the following command in the terminal:
    ```bash
    ./gradlew dokkaHtml
    ```
- To generate documentation in other formats like Javadoc or Markdown, change the task to:
    ```bash
    ./gradlew dokkaJavadoc
    ./gradlew dokkaMarkdown
    ```

### Configuration Options
- You can customize Dokka’s output by adjusting the settings in `build.gradle`.
  
   **Example**:
    ```gradle
    dokka {
        outputDirectory.set(buildDir.resolve("dokka"))
        outputFormat = "html"
        // Other configuration options
    }
    ```

## 5. Pros and Cons of Dokka

### Pros:
- Supports multiple output formats (HTML, Javadoc, Markdown).
- Works with both Kotlin and Java.
- Easily integrates with Gradle and Android Studio.

### Cons:
- Primarily focused on Kotlin, so it might not work as smoothly with Java.
- Some customization options can be tricky and require deeper configuration.

## 6. Why Dokka over Traditional JavaDoc?
- **Kotlin Support**: While Javadoc is primarily designed for Java, Dokka supports both Java and Kotlin projects, making it more versatile for modern Android development.
- **Multiple Formats**: Dokka supports multiple output formats like **HTML, Markdown, and Javadoc**, whereas traditional Javadoc only generates HTML documentation.
- **Customizable Output**: Dokka allows for more customization in documentation generation compared to Javadoc, providing better control over what to include and how to format the output.
- **Seamless Integration**: Dokka integrates easily with Java and Android Studio, making the documentation process smoother in Android development workflows.

  **Example**:
  > Dokka is the ideal choice for Android projects that use both Kotlin and Java. It provides a more flexible and comprehensive documentation solution than traditional Javadoc, supporting a wider range of output formats and customizations.
## 7. Conclusion
Using Dokka in our project ensures that we maintain clean, well-organized API documentation. This will improve collaboration between teammates and make the project easier to maintain in the long run.


## References
- [https://github.com/Kotlin/dokka](https://github.com/Kotlin/dokka)
- [https://kotlinlang.org/docs/dokka-introduction.html](https://kotlinlang.org/docs/dokka-introduction.html)
- [https://plugins.gradle.org/plugin/org.jetbrains.dokka](https://plugins.gradle.org/plugin/org.jetbrains.dokka)
- [https://www.baeldung.com/kotlin/dokka-documentation-introduction](https://www.baeldung.com/kotlin/dokka-documentation-introduction)
- [https://medium.com/androiddevnotes/how-to-use-dokka-documentation-engine-for-android-gradle-to-generate-kdoc-or-javadoc-comments-2b5f177595ec](https://medium.com/androiddevnotes/how-to-use-dokka-documentation-engine-for-android-gradle-to-generate-kdoc-or-javadoc-comments-2b5f177595ec)
