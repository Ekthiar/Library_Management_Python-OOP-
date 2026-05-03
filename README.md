# Library Management System 

A simple and efficient Library Management System built with Python using Object-Oriented Programming (OOP) principles. This system allows users to register, log in, and manage a collection of books.

## ✨ Features
* **User Management:** Register new users and verify credentials via a secure login system.
* **Book Inventory:** Add books with specific IDs, names, and track their available quantity.
* **Borrowing Logic:** Logged-in users can borrow books, which automatically updates the library's stock.
* **Authentication Logic:** Implemented using logical flags to ensure only registered users can access the system.
* **Error Handling:** Uses `try-except` blocks to handle invalid inputs (like non-integer IDs).

## 🛠 Tech Stack
* **Language:** Python 3.x
* **Concepts:** Classes, Objects, Lists, Loops, and Exception Handling.

## 📂 Project Structure
* `Book`: Stores book details (ID, Name, Quantity).
* `User`: Manages user profiles (ID, Name, Password).
* `Library`: The main controller (named `my_library` in the source) that manages all interactions.

## 🚀 How to Run
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/library-management-system.git](https://github.com/yourusername/library-management-system.git)
    ```
2.  **Navigate to the project folder:**
    ```bash
    cd library-management-system
    ```
3.  **Run the script:**
    ```bash
    python main.py
    ```

## 💻 Code Overview
The project uses an instance of the `Library` class called `my_library`. 
- To add a book: `my_library.addBook(id, name, quantity)`
- To add a user: `my_library.addUser(id, name, password)`
- Login check uses a flag:
```python
found_user = False
for user in lbr.users:
    if user.user_id == input_id and user.user_pass == password:
        current_user = user
        found_user = True
        break