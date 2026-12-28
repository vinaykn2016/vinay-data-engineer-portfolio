# Library Management System

## Project Description

This project is a simple Library Management System developed
using Python and Object-Oriented Programming (OOP).

It supports three types of library items:
- Books
- Magazines
- DVDs

Members can borrow and return items, and the system calculates
late fees based on the item type.

The project demonstrates abstraction, inheritance,
encapsulation, polymorphism, and exception handling.

## Reflection Questions

### 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract class because it defines common
properties and methods for all library items while requiring
each child class to implement its own late_fee() method.

If DVD does not implement late_fee(), Python raises a TypeError
when we try to create a DVD object because the abstract method
has not been implemented.

### 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

Accessing item.__available directly raises an AttributeError
because Python uses name mangling for attributes with double
underscores.

We use is_available() to access the availability status through
a public method without directly accessing the internal attribute.

### 3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class attribute shared across
all library item objects and tracks the total number of items
created.

self.title is an instance attribute that stores the title
of each individual library item.