
from PySide6.QtWidgets import QWidget, QLineEdit,QVBoxLayout,QLabel,QPushButton,QMessageBox,QHBoxLayout,QTableWidget,QTableWidgetItem
from PySide6.QtCore import Signal
from .book_management.add_book_window import AddBookWindow
from .book_management.remove_book_window import RemoveBookWindow
from .book_management.update_book_window import UpdateBookWindow


class BookTab(QWidget):

    #signal 
    book_signal = Signal(str)

    def __init__(self,library):
        super().__init__()

        self.setWindowTitle("Book Management")
        self.resize(800, 600)
        self.library = library

        layout_searche = QHBoxLayout()
        layoutH = QHBoxLayout()          
        layout_principale = QVBoxLayout()   # container

        #   @@@@@@@@@@@@@@@@@@      searche bar     @@@@@@@@@@@@@@@@@@@@@@
        searcheLabel = QLabel("Searche : ")
        self.searcheInput = QLineEdit()
        searcheButton = QPushButton("Searche",self)
        refresheButton = QPushButton("Refreshe",self)

        layout_searche.addWidget(searcheLabel)
        layout_searche.addWidget(self.searcheInput)
        layout_searche.addWidget(searcheButton)
        layout_searche.addWidget(refresheButton)

        #   @@@@@@@@@@@@@@@@@@      buttons     @@@@@@@@@@@@@@@@@@@@@@
        addButton = QPushButton("Add Book", self)
        deleteButton = QPushButton("Delete Book",self)
        updateButton = QPushButton("Update",self)

        #   @@@@@@@@@@@@@@@@@@      table     @@@@@@@@@@@@@@@@@@@@@@
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID","Title","Author", "Category","Year","Available"])
        layout_principale.addWidget(self.table)   # ajoute la table
        self.load_book()
        
        #   @@@@@@@@@@@@@@@@@@       container     @@@@@@@@@@@@@@@@@@@@@@

        layoutH.addWidget(addButton)
        layoutH.addWidget(deleteButton)
        layoutH.addWidget(updateButton)

        layout_principale.addLayout(layout_searche)
        layout_principale.addLayout(layoutH)

        self.setLayout(layout_principale)

        #   @@@@@@@@@@@@@@@@@@      fonctions      @@@@@@@@@@@@@@@@@@@@@@
        searcheButton.clicked.connect(self.searche_book)
        addButton.clicked.connect(self.add_book)
        deleteButton.clicked.connect(self.remove_book)
        updateButton.clicked.connect(self.update_book)
        refresheButton.clicked.connect(self.load_book)

        #           --------------  méthode pour les boutons -------------------
    
    def searche_book(self):
        mot = self.searcheInput.text().strip()
        if mot =="":
            self.load_book()
            return 
        listBook=[]
        for book in self.library.list_books():
            if mot.lower() in book.get_title().lower():
                listBook.append(book)
        self.affiche_books(listBook)


    def add_book(self):                                     #ajoute book
        self.add_book_window = AddBookWindow(self.library)
        self.add_book_window.book_added.connect(self.on_book_added)   # recoire le signla  
        self.add_book_window.show()
        

    def remove_book(self):                                  #remove book
        self.remove_book_window = RemoveBookWindow(self.library)
        self.remove_book_window.book_removed.connect(self.on_book_removed) # capture du signal 
        self.remove_book_window.show()
    
                                                # update_book 
    def update_book(self):
        self.update_book_window = UpdateBookWindow(self.library)
        self.update_book_window.book_updated.connect(self.on_book_updated)
        self.update_book_window.show()
        #print("update clicked")
    
    def on_book_added(self):
        self.load_book()
        self.book_signal.emit("add")

    def on_book_removed(self):
        self.load_book()
        self.book_signal.emit("removed")

    def on_book_updated(self):
        self.load_book()
        self.book_signal.emit("updated")

                                        #load book
    def load_book(self):
        self.list_book = self.library.list_books()
        self.affiche_books(self.list_book)
        
                                        #affiche books
    def affiche_books(self,listBook):
        self.list_book = listBook
        self.table.setRowCount(len(self.list_book))
        for i in range(len(self.list_book)):
            self.table.setItem(i, 0, QTableWidgetItem(f"{self.list_book[i].get_id()}")) #Les objets transportent avec eux leurs données et leurs méthodes.
            self.table.setItem(i, 1, QTableWidgetItem(self.list_book[i].get_title()))
            self.table.setItem(i, 2, QTableWidgetItem(self.list_book[i].get_author()))
            self.table.setItem(i, 3, QTableWidgetItem(self.list_book[i].get_category()))
            self.table.setItem(i, 4, QTableWidgetItem(f"{self.list_book[i].get_year()}"))
            self.table.setItem(i, 5, QTableWidgetItem(f"{self.list_book[i].is_available()}"))

    
        