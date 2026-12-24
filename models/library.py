from .user import User
from .book import Book
from .loan import Loan
from datetime import datetime,timedelta
import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "library.json"

class Library:
    """
    Represents a library management system.
    This class manages the collection of books, users,
    and loans. It provides methods to add, update,
    remove, search, borrow, and return books, as well
    as save and load the library data.
    """

    def __init__(self):
        """
        Initialize a new library.
        Creates empty collections for books, users,
        and loans.
        """
        self.__books = []
        self.__users = []
        self.__loans = []

    def add_book(self, book: Book) -> bool:
        """
        Add a book to the library.
        Args:
            book (Book): The book to add.
        Returns:
            bool: True if the book was successfully added,
            False otherwise.
        """
        if self.find_book(book.get_id()) is not None :   # si book existe on ne l'ajoute pas 
            return False
        
        self.__books.append(book)
        return True


    def remove_book(self, book_id: int) -> bool:
        """
        Remove a book from the library.
        Args:
            book_id (int): The unique identifier of the book.
        Returns:
            bool: True if the book was successfully removed,
            False otherwise.
        """
        book = self.find_book(book_id)
        if book is None:
            return False
        self.__books.remove(book)
        return True
    
    def update_book(
        self,
        book_id: int,
        title: str,
        author: str,
        category: str,
        year: int
    ) -> bool:
        """
        Update the information of an existing book.

        Args:
            book_id (int): The unique identifier of the book.
            title (str): The new title.
            author (str): The new author.
            category (str): The new category.
            year (int): The new publication year.

        Returns:
            bool: True if the book was successfully updated,
            False otherwise.
        """
        book = self.find_book(book_id)
        if book is None :
            return False
        book.set_title(title)
        book.set_author(author)
        book.set_category(category)
        book.set_year(year)
        return True

    def find_book(self, book_id: int) -> Book | None:
        """
        Find a book by its unique identifier.
        Args:
            book_id (int): The unique identifier of the book.
        Returns:
            Book | None: The matching book if found,
            otherwise None.
        """
        for b in self.__books:
            if b.get_id() == book_id  :
                return b
        return None

    def list_books(self) -> list[Book]:
        """
        Return all books in the library.
        Returns:
            list[Book]: A list containing all books.
        """
        return self.__books

    def add_user(self, user: User) -> bool:
        """
        Add a new user to the library.
        Args:user (User): The user to add.
        Returns:
            bool: True if the user was successfully added,
            False otherwise.
        """
        if self.find_user(user.get_id()) is not None :
            return False
        self.__users.append(user)
        return True 
    

    def remove_user(self, user_id: int) -> bool:
        """
        Remove a user from the library.
        Args:
            user_id (int): The unique identifier of the user.
        Returns:
            bool: True if the user was successfully removed,
            False otherwise.
        """
        user = self.find_user(user_id)
        if user is None:
            return False
        self.__users.remove(user)
        return True
    
    def update_user(
        self,
        user_id: int,
        name: str,
        lastName: str,
        email: str,
    ) -> bool:
        """
        Update the information of an existing user.

        Args:
            user_id (int): The unique identifier of the user.
            name (str): The new name.
            lastName (str): The new lastName.
            email (str): The new email adress.

        Returns:
            bool: True if the user was successfully updated,
            False otherwise.
        """
        user = self.find_user(user_id)
        if user is None :
            return False
        user.set_name(name)
        user.set_last_name(lastName)
        user.set_email(email)
        return True

    def find_user(self, user_id: int) -> User | None:
        """
        Find a user by their unique identifier.

        Args:
            user_id (int): The unique identifier of the user.

        Returns:
            User | None: The matching user if found,
            otherwise None.
        """
        for user in self.__users:
            if user.get_id() == user_id :
                return user
        return None

    def list_users(self) -> list[User]:
        """
        Return all registered users.
        Returns:
            list[User]: A list containing all users.
        """
        return self.__users

    def borrow_book(self, user_id: int, book_id: int) -> bool:
        """
        Allow a user to borrow a book.
        The method verifies that the user and the book
        exist and that the book is available before
        creating a new loan.
        Args:
            user_id (int): The unique identifier of the user.
            book_id (int): The unique identifier of the book.
        Returns:
            bool: True if the borrowing operation was successful,
            False otherwise.
        """
        book = self.find_book(book_id)
        if book is None:
            return False
        user = self.find_user(user_id)
        if user is None:
            return False
        if book.is_available():
            book.change_availability()
            loan = Loan(datetime.now(),return_date =None ,user=user, book=book)
            self.__loans.append(loan)
            user.emprunter(book)
            return True
        return False


    def return_book(self, user_id: int, book_id: int) -> bool:
        """
        Process the return of a borrowed book.
        Updates the book's availability and closes
        the corresponding loan.
        Args:
            user_id (int): The unique identifier of the user.
            book_id (int): The unique identifier of the book.
        Returns:
            bool: True if the return operation was successful,
            False otherwise.
        """
        user = self.find_user(user_id)
        if user is None :   
            return False
        book = self.find_book(book_id)
        if book is None :
            return False
        for loan in self.__loans:
            if loan.get_user().get_id() == user_id and loan.get_book().get_id()==book_id and not loan.is_returned():
                loan.return_book()
                book.change_availability()
                user.retourner(book)
                return True
        return False
        

    def list_loans(self) -> list[Loan]:
        """
        Return all recorded loans.
        Returns:
            list[Loan]: A list containing all loans.
        """
        return self.__loans

    def save(self):
        """
        Save the library data.
        Stores books, users, and loans in persistent
        storage (e.g., JSON files).
        """
        data={}

        users =[u.to_dict() for u in self.__users]
        data["users"]=users

        books=[b.to_dict() for b in self.__books]
        data["books"]=books

        loans=[l.to_dict() for l in self.__loans]
        data["loans"]=loans
        

        with open(DATA_FILE,"w",encoding="utf-8") as file:
            json.dump(data,file,indent=4,ensure_ascii=False)
        

    def load(self):
        """
        Load the library data.
        Restores books, users, and loans from
        persistent storage.
        """
        with open(DATA_FILE,"r",encoding='utf-8') as file:
            data = json.load(file)
            users = data["users"]
            books = data["books"]
            loans = data["loans"]

            self.__users.clear()
            self.__books.clear()
            self.__loans.clear()

            for u in users:
                self.__users.append(User.from_dict(u))

            for b in books:
                self.__books.append(Book.from_dict(b))
            
            for l in loans:
                borrowing_date = datetime.fromisoformat(l["borrowing_date"])

                if l["return_date"] is None:
                    return_date = None
                else:
                    return_date= datetime.fromisoformat(l["return_date"])

                user = self.find_user(l["user"])
                book = self.find_book(l["book"])
                if user is None or book is None:
                    continue
                loan = Loan(borrowing_date,return_date,user,book)
                self.__loans.append(loan)
    
    def next_book_id(self):
        if len(self.__books) == 0:
            return 1

        return max(book.get_id() for book in self.__books) + 1
    
    def next_user_id(self):
        if len(self.__users) == 0:
            return 1

        return max(u.get_id() for u in self.__users) + 1