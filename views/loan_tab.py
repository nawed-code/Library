from PySide6.QtWidgets import QWidget, QLineEdit,QVBoxLayout,QLabel,QPushButton,QMessageBox,QHBoxLayout,QTableWidget,QTableWidgetItem
from .loan_management.borrow_book_window import BorrowBookWindow
from .loan_management.return_book_window import ReturnBookWindow

class LoanTab(QWidget):

    def __init__(self,library):
        super().__init__()

        self.setWindowTitle("Loan Management")
        self.resize(800, 800)
        self.library = library

        layout_searche = QHBoxLayout()
        layoutH = QHBoxLayout()          
        layout_principale = QVBoxLayout()   # container

        #   @@@@@@@@@@@@@@@@@@      searche bar     @@@@@@@@@@@@@@@@@@@@@@
        searcheLabel = QLabel("Searche : ")
        self.searcheInput = QLineEdit()
        searcheButton = QPushButton("Searche",self)

        layout_searche.addWidget(searcheLabel)
        layout_searche.addWidget(self.searcheInput)
        layout_searche.addWidget(searcheButton)

        #   @@@@@@@@@@@@@@@@@@      buttons     @@@@@@@@@@@@@@@@@@@@@@
        addButton = QPushButton("Borrow Book", self)
        deleteButton = QPushButton("Return Book",self)
        #updateButton = QPushButton("Update",self)

        #   @@@@@@@@@@@@@@@@@@      table     @@@@@@@@@@@@@@@@@@@@@@
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(["User name","User id","Book name","Book id","Borrowed date", "Return date","Due date","Is late ?"])
        layout_principale.addWidget(self.table)   # ajoute la table
        self.load_loan()
        
        #   @@@@@@@@@@@@@@@@@@       container     @@@@@@@@@@@@@@@@@@@@@@

        layoutH.addWidget(addButton)
        layoutH.addWidget(deleteButton)
        #layoutH.addWidget(updateButton)

        layout_principale.addLayout(layout_searche)
        layout_principale.addLayout(layoutH)

        self.setLayout(layout_principale)

    #   @@@@@@@@@@@@@@@@@@      fonctions      @@@@@@@@@@@@@@@@@@@@@@
        searcheButton.clicked.connect(self.searche_loan)
        addButton.clicked.connect(self.borrow_book)
        deleteButton.clicked.connect(self.return_book)
        #updateButton.clicked.connect(self.update_book)

        #           --------------  méthode pour les boutons -------------------
    
    def searche_loan(self):
        mot = self.searcheInput.text().strip()
        if mot =="":
            self.load_loan()
            return 
        listLoan=[]
        for loan in self.library.list_loans():
            if mot.lower() in loan.get_user().get_name().lower():
                listLoan.append(loan)
        self.affiche_loans(listLoan)


    def borrow_book(self):                                     #ajoute book
        self.add_book_window = BorrowBookWindow(self.library)
        #self.add_book_window.book_added.connect(self.on_book_added)   # recoire le signla  
        self.add_book_window.show()
        

    def return_book(self):                                  #remove book
        self.remove_book_window = ReturnBookWindow(self.library)
        #self.remove_book_window.book_removed.connect(self.on_book_removed) # capture du signal 
        self.remove_book_window.show()
    
    """                                          # update_book 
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

    """                                  #load book
    def load_loan(self):
        self.list_loans = self.library.list_loans()
        self.affiche_loans(self.list_loans)
        
                                      #affiche books
    def affiche_loans(self,listLoans):
        self.list_loans = listLoans
        self.table.setRowCount(len(self.list_loans))
        for i in range(len(self.list_loans)):
            self.table.setItem(i, 0, QTableWidgetItem(f"{self.list_loans[i].get_user()}")) #Les objets transportent avec eux leurs données et leurs méthodes.
            self.table.setItem(i, 1, QTableWidgetItem(f"{self.list_loans[i].get_user().get_id()}"))
            self.table.setItem(i, 2, QTableWidgetItem(self.list_loans[i].get_book().get_title()))
            self.table.setItem(i, 3, QTableWidgetItem(f"{self.list_loans[i].get_book().get_id()}"))
            self.table.setItem(i, 4, QTableWidgetItem(f"{self.list_loans[i].get_borrowed_date()}"))
            self.table.setItem(i, 5, QTableWidgetItem(f"{self.list_loans[i].get_return_date()}"))
            self.table.setItem(i, 6, QTableWidgetItem(f"{self.list_loans[i].get_due_date}"))
            self.table.setItem(i, 7, QTableWidgetItem(f"{self.list_loans[i].is_late}"))

    
        