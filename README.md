**Password Strength Checker
Cyber Security | Project 1**

A Python-based password strength checker developed as part of the DecodeLabs Cyber Security Project 1.

The program evaluates a password using basic security criteria including length, numbers, uppercase letters, and symbols. It also includes an additional check against a predefined list of common passwords to prevent commonly used passwords from receiving a stronger classification.

**Project Objective**

The objective of this project is to create a program that evaluates whether a password is Weak, Medium, or Strong.
The DecodeLabs project requirements focus on:
Checking password length
Checking the use of numbers
Checking for symbols
Checking for uppercase letters
Displaying the resulting password strength

 **Password Security Checks**
 
The Password Strength Checker evaluates several characteristics of the supplied password.

Password Length
The program first checks whether the password contains at least 8 characters.
If the password is shorter than 8 characters, the program returns: FAIL

This length threshold is the implementation rule used in this project.

Numbers
The program checks whether the password contains at least one numeric character.
Python's isdigit() method is used to identify numeric characters.

Uppercase Letters
The program checks whether the password contains at least one uppercase character.
Python's issupper() method is used for this check.

Symbols
The program checks whether the password contains a symbol.
This is implemented using Python's unicodedata.category() function. Characters whose Unicode category begins with 'P' or 'S' are treated as symbols for the purpose of this project.

**Common Password Detection**

The checker also compares the password against a predefined collection of commonly used passwords.

Examples in the list include:
password
password1
12345678
123456789
iloveyou
welcome1
admin123
qwerty123
letmein123
trustno1

If the password matches one of these entries, its final classification is changed to: WEAK

This provides an additional security check beyond simply measuring character variety.

**Strength Classification**

The password receives a score based on three character criteria:
Number present
Uppercase letter present
Symbol present

Each satisfied criterion contributes one point.

Score	Classification
0–1	WEAK
2	MEDIUM
3	STRONG

A password identified as a common password is classified as WEAK, regardless of its calculated character-based score.

 **Password Evaluation Logic**

The program follows a simple evaluation process:

User enters password
        ↓
Check password length
        ↓
If shorter than 8 characters
        ↓
       FAIL

Otherwise
        ↓
Check for number
        ↓
Check for uppercase letter
        ↓
Check for symbol
        ↓
Check against common passwords
        ↓
Calculate score
        ↓
Classify password
        ↓
Display result

This approach demonstrates how conditional logic and character analysis can be applied to a basic cybersecurity problem.

**Security Consideration**

The project demonstrates an important principle of password security: character variety alone does not necessarily make a password secure. For example, a password can contain numbers, uppercase letters, and symbols while still being included in a list of commonly used passwords.
The additional common-password check helps address this limitation by preventing known common entries in the predefined list from receiving a stronger classification.

**Technologies and Concepts**

Technology
Python 3
Programming Concepts
User input
Variables
String handling
if, elif, and else statements
Boolean conditions
any()
sum()
Sets
Functions and methods
Character classification
Unicode character categories
Cybersecurity Concepts
Password strength evaluation
Password validation
Common-password detection
Character diversity
Basic security logic
Defensive security programming

 **Testing**
 
The program can be tested using different password characteristics to verify that each security check behaves as expected.

Test Case	Purpose
Password shorter than 8 characters	Tests the minimum length validation
Password containing a number	Tests numeric character detection
Password containing an uppercase letter	Tests uppercase character detection
Password containing a symbol	Tests symbol detection
Password containing numbers and uppercase letters	Tests multi-criteria scoring
Password containing numbers, uppercase letters, and symbols	Tests STRONG classification
Password containing two criteria	Tests MEDIUM classification
Password containing zero or one criterion	Tests WEAK classification
Common password from the predefined list	Tests common-password detection

 **How to Run**
 
Requirements
Python 3.x
A terminal or Python-compatible development environment

**Steps**

Clone or download the repository.
Open a terminal in the project directory.
Run the Python program:
python "password strength checker.py"
Enter the password you want to analyze.
Review the displayed result.

**Skills Demonstrated**

This project demonstrates practical application of:
Python programming
String manipulation
Conditional logic
Boolean evaluation
Character classification
Input validation
Set-based data storage
Unicode character analysis
Password security concepts
Basic security-oriented programming
Testing and troubleshooting


**Project Context**
This project was completed as Cyber Security Project 1: Password Strength Checker under the DecodeLabs Industrial Training Kit, Batch 2026. The project is presented as a defensive cybersecurity exercise focused on security logic, data validation, string handling, and conditional checks. The implementation satisfies the core password-checking requirements by evaluating password length, numbers, uppercase letters, and symbols, while also extending the basic functionality with common-password detection.
 
