import streamlit as st
from database import (
    add_new_user,
    find_user_by_username,
    get_all_users,
    add_new_book,
    get_all_books,
    get_all_borrowed_records,
    record_book_return,
    record_book_borrowing,
    find_book_by_id,
    update_book_details,
    delete_book_by_id,
)

def show_signup_page():
    st.title("Signup Page")
    with st.form("signup_form"):
        new_username = st.text_input("Create Username")
        new_password = st.text_input("Create Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        signup_button_pressed = st.form_submit_button("Signup")

        if signup_button_pressed:
            handle_signup(new_username, new_password, confirm_password)

def handle_signup(username, password, confirm_password):
    if password == confirm_password:
        if find_user_by_username(username):
            st.error("Username already taken. Please choose another one.")
        else:
            add_new_user(username, password)
            st.success("Account created successfully! Please proceed to login.")
    else:
        st.error("Passwords do not match.")

def show_login_page():
    st.title("Login Page")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_button_pressed = st.form_submit_button("Login")

        if login_button_pressed:
            handle_login(username, password)

def handle_login(username, password):
    user = find_user_by_username(username)
    if user and user["password"] == password:
        st.session_state["logged_in_user"] = username
        if username == "admin":
            st.session_state["user_role"] = "admin"
        else:
            st.session_state["user_role"] = "user"
        st.rerun()
    else:
        st.error("Incorrect username or password.")

def handle_logout():
    st.session_state["logged_in_user"] = None
    st.session_state["user_role"] = None
    st.rerun()

def display_admin_menu():
    st.title("Admin Control Panel")
    admin_menu_options = [
        "Add New Book",
        "Delete Book",
        "View All Users",
        "View Borrowed Books",
        "Search for a Book",
    ]
    selected_option = st.sidebar.selectbox("Admin Menu", admin_menu_options)

    if selected_option == "Add New Book":
        show_add_book_section()
    elif selected_option == "Delete Book":
        show_delete_book_section()
    elif selected_option == "View All Users":
        show_all_users_section()
    elif selected_option == "View Borrowed Books":
        show_borrowed_books_section()
    elif selected_option == "Search for a Book":
        show_search_book_section()

def show_add_book_section():
    st.subheader("Add a New Book to the Library")
    with st.form("add_book_form"):
        book_title = st.text_input("Book Title")
        book_author = st.text_input("Book Author")
        book_id = st.text_input("Unique Book ID")
        total_copies = st.number_input("Number of Copies", min_value=1, value=1)
        add_book_button_pressed = st.form_submit_button("Add Book")

        if add_book_button_pressed:
            add_new_book(book_title, book_author, book_id, total_copies)
            st.success("Book has been added successfully!")

def show_delete_book_section():
    st.subheader("Delete a Book from the Library")
    all_books = get_all_books()
    if all_books:
        book_display_list = []
        for book in all_books:
            book_display_list.append(book['title'] + " (" + book['book_id'] + ")")
        
        book_to_delete_display = st.selectbox(
            "Select a book to delete",
            book_display_list,
        )
        if st.button("Delete Book"):
            book_id_to_delete = book_to_delete_display.split(" (")[-1].replace(")", "")
            delete_book_by_id(book_id_to_delete)
            st.success("Book '" + book_to_delete_display + "' has been deleted.")
    else:
        st.info("There are no books in the library to delete.")

def show_all_users_section():
    st.subheader("List of All Registered Users")
    all_users = get_all_users()
    if all_users:
        for user in all_users:
            st.write(user['username'])
    else:
        st.info("No users have registered yet.")

def show_borrowed_books_section():
    st.subheader("List of Currently Borrowed Books")
    borrowed_records = get_all_borrowed_records()
    if borrowed_records:
        for record in borrowed_records:
            st.write("Username: " + record['username'] + ", Book ID: " + record['book_id'])
    else:
        st.info("No books are currently borrowed.")

def show_search_book_section():
    st.subheader("Search for a Book")
    search_query = st.text_input("Enter title, author, or book ID to search")
    if st.button("Search"):
        handle_book_search(search_query)

def handle_book_search(query):
    all_books = get_all_books()
    search_results = []
    for book in all_books:
        if (
            query.lower() in book["title"].lower()
            or query.lower() in book["author"].lower()
            or query.lower() in book["book_id"].lower()
        ):
            search_results.append(book)

    if search_results:
        for book in search_results:
            st.write("Title: " + book['title'] + ", Author: " + book['author'] + ", ID: " + book['book_id'])
    else:
        st.info("No books were found matching your search criteria.")

def display_user_menu():
    st.title("User Dashboard")
    user_menu_options = [
        "View All Books",
        "Borrow a Book",
        "Return a Book",
        "Search for a Book",
    ]
    selected_option = st.sidebar.selectbox("User Menu", user_menu_options)

    if selected_option == "View All Books":
        show_all_books_for_user()
    elif selected_option == "Borrow a Book":
        show_borrow_book_for_user()
    elif selected_option == "Return a Book":
        show_return_book_for_user()
    elif selected_option == "Search for a Book":
        show_search_book_section()

def show_all_books_for_user():
    st.subheader("All Available Books in the Library")
    all_books = get_all_books()
    if all_books:
        for book in all_books:
             st.write(
                "Title: " + book['title'] + 
                ", Author: " + book['author'] + 
                ", ID: " + book['book_id'] + 
                ", Available Copies: " + str(book['available_copies'])
            )
    else:
        st.info("The library is currently empty.")

def show_borrow_book_for_user():
    st.subheader("Borrow a Book from the Library")
    all_books = get_all_books()
    if all_books:
        book_display_list = []
        for book in all_books:
            book_display_list.append(book['title'] + " (" + book['book_id'] + ")")

        book_to_borrow_display = st.selectbox(
            "Select a book to borrow",
            book_display_list,
        )
        if st.button("Borrow Book"):
            book_id_to_borrow = book_to_borrow_display.split(" (")[-1].replace(")", "")
            handle_book_borrowing(book_id_to_borrow)
    else:
        st.info("There are no books available to borrow.")

def handle_book_borrowing(book_id):
    book = find_book_by_id(book_id)
    if book and book["available_copies"] > 0:
        logged_in_user = st.session_state.get("logged_in_user")
        record_book_borrowing(logged_in_user, book_id)
        book["available_copies"] = book["available_copies"] - 1
        update_book_details(book_id, book)
        st.success("You have successfully borrowed '" + book['title'] + "'.")
    else:
        st.error("This book is currently out of stock.")

def show_return_book_for_user():
    st.subheader("Return a Borrowed Book")
    logged_in_user = st.session_state.get("logged_in_user")
    all_borrowed_records = get_all_borrowed_records()
    
    user_borrowed_books = []
    for record in all_borrowed_records:
        if record["username"] == logged_in_user:
            user_borrowed_books.append(record)

    if user_borrowed_books:
        book_display_list = []
        for b in user_borrowed_books:
            book = find_book_by_id(b['book_id'])
            book_display_list.append(book['title'] + " (" + b['book_id'] + ")")

        book_to_return_display = st.selectbox(
            "Select a book to return",
            book_display_list,
        )
        if st.button("Return Book"):
            book_id_to_return = book_to_return_display.split(" (")[-1].replace(")", "")
            handle_book_return(book_id_to_return)
    else:
        st.info("You have not borrowed any books.")

def handle_book_return(book_id):
    logged_in_user = st.session_state.get("logged_in_user")
    record_book_return(logged_in_user, book_id)
    book = find_book_by_id(book_id)
    if book:
        book["available_copies"] = book["available_copies"] + 1
        update_book_details(book_id, book)
        st.success("You have successfully returned '" + book['title'] + "'.")

def initialize_session_state():
    if "logged_in_user" not in st.session_state:
        st.session_state["logged_in_user"] = None
    if "user_role" not in st.session_state:
        st.session_state["user_role"] = None

def display_main_page():
    st.title("Digital Library Management System")
    initialize_session_state()

    logged_in_user = st.session_state.get("logged_in_user")
    user_role = st.session_state.get("user_role")

    if logged_in_user:
        st.sidebar.success("Welcome, " + logged_in_user + "!")
        if st.sidebar.button("Logout"):
            handle_logout()

        if user_role == "admin":
            display_admin_menu()
        else:
            display_user_menu()
    else:
        main_menu_options = ["Login", "Signup", "About"]
        selected_option = st.sidebar.selectbox("Main Menu", main_menu_options)

        if selected_option == "Login":
            show_login_page()
        elif selected_option == "Signup":
            show_signup_page()
        elif selected_option == "About":
            st.info("Welcome to the Digital Library Management System.")

if __name__ == "__main__":
    display_main_page()