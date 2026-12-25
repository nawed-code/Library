# Library Management 

A desktop application for managing a library system developed with Python and PySide6.

## Home

![Home](images/home.png)

## Book Management

![Books](images/book.png)

## User Management

![Users](images/user.png)

## Loan Management

![Loans](images/loan.png)

## Description

Library Management System is an object-oriented application that allows users to manage books, users, and loans through a graphical interface.

The project focuses on clean architecture, data management, and the implementation of real-world software development practices.

## Features

### Book management
- Add new books
- Update book information
- Delete books
- Search and display books
- Manage book availability

### User management
- Add and manage library users
- Store user information
- Search users

### Loan management
- Borrow books
- Return books
- Track borrowing and return dates
- Detect late returns

### Data persistence
- Save library data in JSON format
- Load data automatically when starting the application

## Architecture

The project follows an object-oriented design:
library-management/
├── data
│   └── library.json
├── images
│   ├── book.png
│   ├── home.png
│   ├── loan.png
│   └── user.png
├── main.py
├── models
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-313.pyc
│   │   ├── book.cpython-313.pyc
│   │   ├── librarian.cpython-313.pyc
│   │   ├── library.cpython-313.pyc
│   │   ├── loan.cpython-313.pyc
│   │   ├── person.cpython-313.pyc
│   │   └── user.cpython-313.pyc
│   ├── book.py
│   ├── librarian.py
│   ├── library.py
│   ├── loan.py
│   ├── person.py
│   └── user.py
├── README.md
├── resources
│   ├── bookwall.jpg
│   └── humain_book.jpg
├── UML.pdf
└── views
    ├── __init__.py
    ├── __pycache__
    │   ├── __init__.cpython-313.pyc
    │   ├── add_book_window.cpython-313.pyc
    │   ├── book_tab.cpython-313.pyc
    │   ├── book_window.cpython-313.pyc
    │   ├── borrow_book_window.cpython-313.pyc
    │   ├── home_tab.cpython-313.pyc
    │   ├── loan_tab.cpython-313.pyc
    │   ├── main_window.cpython-313.pyc
    │   ├── remove_book_window.cpython-313.pyc
    │   ├── return_book_window.cpython-313.pyc
    │   ├── update_book_window.cpython-313.pyc
    │   └── user_tab.cpython-313.pyc
    ├── book_management
    │   ├── __init__.py
    │   ├── __pycache__
    │   │   ├── __init__.cpython-313.pyc
    │   │   ├── add_book_window.cpython-313.pyc
    │   │   ├── remove_book_window.cpython-313.pyc
    │   │   └── update_book_window.cpython-313.pyc
    │   ├── add_book_window.py
    │   ├── remove_book_window.py
    │   └── update_book_window.py
    ├── book_tab.py
    ├── home_tab.py
    ├── loan_management
    │   ├── __init__.py
    │   ├── __pycache__
    │   │   ├── __init__.cpython-313.pyc
    │   │   ├── borrow_book_window.cpython-313.pyc
    │   │   └── return_book_window.cpython-313.pyc
    │   ├── borrow_book_window.py
    │   └── return_book_window.py
    ├── loan_tab.py
    ├── main_window.py
    ├── user_management
    │   ├── __init__.py
    │   ├── __pycache__
    │   │   ├── __init__.cpython-313.pyc
    │   │   ├── add_user_window.cpython-313.pyc
    │   │   ├── remove_user_window.cpython-313.pyc
    │   │   └── update_user_window.cpython-313.pyc
    │   ├── add_user_window.py
    │   ├── remove_user_window.py
    │   └── update_user_window.py
    └── user_tab.py



## Technologies

- Python 3
- PySide6 (Qt Framework)
- Object-Oriented Programming
- JSON data storage
- Git / GitHub

## Concepts implemented

- Classes and objects
- Encapsulation
- Inheritance
- Type hints
- Exception handling
- File management
- GUI development
- Separation between business logic and user interface

## Future improvements

- Add database support (SQLite/PostgreSQL)
- Add authentication system
- Improve UI design with Qt Style Sheets
- Export reports
- Add advanced search filters
