# Discount Calculator (Python GUI)

A simple desktop application built with **Python & Tkinter** to
calculate the final price after applying a discount.

This project demonstrates: 

- Basic GUI development using Tkinter 
- Event-driven programming
- Input validation
- Clean separation between logic and interface

------------------------------------------------------------------------

## How to Run the Application

### 1️⃣ Make sure Python is installed

Check your Python version:

``` bash
python3 --version
```

If not installed, download from: https://www.python.org/downloads/

------------------------------------------------------------------------

### 2️⃣ Run the application

Navigate to the project directory and run:

``` bash
python3 discount_calculator.py
```

The GUI window should appear immediately.

------------------------------------------------------------------------

## Application Overview

The application allows users to:

-   Enter the **Original Price**
-   Enter the **Discount (%)**
-   Click **Calculate**
-   View the final price after discount

The result will be displayed in Indonesian Rupiah format (Rp).

------------------------------------------------------------------------

## How It Works (Brief Overview)

The application separates:

-   **Business Logic** → handled inside a function\
-   **User Interface (GUI)** → built using Tkinter widgets\
-   **Event Handling** → triggered when the "Calculate" button is
    clicked

This structure keeps the code clean, readable, and maintainable.

------------------------------------------------------------------------

## Input Validation Features

To ensure the application works properly, several validations are
implemented:

### ✔ Numeric Input Only

If the user enters text or invalid characters: - The app will display an
error message - The program will not crash

### ✔ Price Must Be Greater Than 0

-   Price cannot be negative
-   Price cannot be zero

### ✔ Discount Range Validation

-   Discount must be between **0% and 100%**
-   Values below 0 or above 100 will trigger an error

### ✔ Formatted Output

The final price is displayed with: - Currency prefix: `Rp` - Two decimal
places (e.g., `Rp15000.00`)

------------------------------------------------------------------------

## Technologies Used

-   Python 3.x
-   Tkinter (built-in GUI library)
-   Event-driven programming approach

------------------------------------------------------------------------

## Notes

-   This is a desktop-based application (not web-based).
-   No additional libraries are required.
-   Tkinter comes pre-installed with official Python distributions.

------------------------------------------------------------------------

## Purpose of This Project

This project demonstrates practical understanding of:

-   Python fundamentals
-   Functions & modular structure
-   GUI development
-   Input validation & error handling
-   Clean coding practices

------------------------------------------------------------------------

Thank you for reviewing this project 🙌
