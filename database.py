import json
import os

DATA_DIRECTORY = os.path.join(os.path.dirname(__file__), "data")
USERS_FILE_PATH = os.path.join(DATA_DIRECTORY, "users.json")
BOOKS_FILE_PATH = os.path.join(DATA_DIRECTORY, "books.json")
BORROWED_RECORDS_FILE_PATH = os.path.join(DATA_DIRECTORY, "borrowed.json")

def read_json_file(file_path):
    try:
        with open(file_path, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def write_json_file(file_path, data):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

def add_new_user(username, password):
    all_users = read_json_file(USERS_FILE_PATH)
    new_user = {"username": username, "password": password}
    all_users.append(new_user)
    write_json_file(USERS_FILE_PATH, all_users)

def find_user_by_username(username):
    all_users = read_json_file(USERS_FILE_PATH)
    for user in all_users:
        if user["username"] == username:
            return user
    return None

def get_all_users():
    return read_json_file(USERS_FILE_PATH)

def add_new_book(title, author, book_id, total_copies):
    all_books = read_json_file(BOOKS_FILE_PATH)
    new_book = {
        "title": title,
        "author": author,
        "book_id": book_id,
        "total_copies": total_copies,
        "available_copies": total_copies
    }
    all_books.append(new_book)
    write_json_file(BOOKS_FILE_PATH, all_books)

def find_book_by_id(book_id):
    all_books = read_json_file(BOOKS_FILE_PATH)
    for book in all_books:
        if book["book_id"] == book_id:
            return book
    return None

def update_book_details(book_id, book_data):
    all_books = read_json_file(BOOKS_FILE_PATH)
    for index, book in enumerate(all_books):
        if book["book_id"] == book_id:
            all_books[index] = book_data
            write_json_file(BOOKS_FILE_PATH, all_books)
            return

def delete_book_by_id(book_id):
    all_books = read_json_file(BOOKS_FILE_PATH)
    updated_book_list = []
    for book in all_books:
        if book["book_id"] != book_id:
            updated_book_list.append(book)
    write_json_file(BOOKS_FILE_PATH, updated_book_list)

def get_all_books():
    return read_json_file(BOOKS_FILE_PATH)

def record_book_borrowing(username, book_id):
    borrowed_records = read_json_file(BORROWED_RECORDS_FILE_PATH)
    new_record = {"username": username, "book_id": book_id}
    borrowed_records.append(new_record)
    write_json_file(BORROWED_RECORDS_FILE_PATH, borrowed_records)

def record_book_return(username, book_id):
    borrowed_records = read_json_file(BORROWED_RECORDS_FILE_PATH)
    updated_records = []
    for record in borrowed_records:
        if not (record["username"] == username and record["book_id"] == book_id):
            updated_records.append(record)
    write_json_file(BORROWED_RECORDS_FILE_PATH, updated_records)

def get_all_borrowed_records():
    return read_json_file(BORROWED_RECORDS_FILE_PATH)