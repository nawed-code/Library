from PySide6.QtWidgets import QWidget, QPushButton,QVBoxLayout, QHBoxLayout,QTabWidget,QLabel
from .book_tab import BookTab
from .loan_tab import LoanTab
from .user_tab import UserTab
from .home_tab import HomeTab

class MainWindow(QWidget):

    def __init__(self,library):
        super().__init__()

        self.setWindowTitle("Library Management")
        self.resize(800, 600)
        self.library = library

                                            # -----------  partie onglets -----------
        self.home = HomeTab(self.library)
        self.books = BookTab(self.library)
        self.users = UserTab(self.library)
        self.loans = LoanTab(self.library)

        main_layout= QVBoxLayout()          #container 
        self.tabs = QTabWidget()                 #onglet 
        self.tabs.addTab(self.home,"Home")
        self.tabs.addTab(self.books,"Book")
        self.tabs.addTab(self.users,"User")
        self.tabs.addTab(self.loans,"Loan")

        main_layout.addWidget(self.tabs) 

        self.status_label = QLabel("Status : Ready")         #status 
        main_layout.addWidget(self.status_label)
        self.setLayout(main_layout)

        self.books.book_signal.connect(self.set_status)     #capter les signaux 
        self.loans.loan_signal.connect(self.set_status)
        self.users.user_signal.connect(self.set_status)

                                                            #set status
    def set_status(self,message):
        messages = {
            "add": "Status : Book added successfully",
            "removed": "Status : Book removed successfully",
            "updated": "Status : Book updated successfully",
            "borrowed": "Status : Book borrowed successfully",
            "returned": "Status : Book returned successfully",
            "userAdded": "Status : User added successfully",
            "userRemoved": "Status : User removed successfully",
            "userUpdated": "Status : User updated successfully"
        }
        self.status_label.setText(messages.get(message.strip(), "Status : Ready"))