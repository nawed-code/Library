from PySide6.QtWidgets import QWidget, QLineEdit,QVBoxLayout,QLabel,QPushButton,QMessageBox
from PySide6.QtCore import Signal

class ReturnBookWindow(QWidget):

    book_returned = Signal()

    def __init__(self,library):
        super().__init__()

        self.library = library
        self.setWindowTitle("Return a book")
        self.resize(300,200)

        user_id_label = QLabel("User id :")
        book_id_label = QLabel("Book id :")

        self.user_id_input = QLineEdit()
        self.book_id_input = QLineEdit()

        button = QPushButton("Return",self)
        button.clicked.connect(self.return_book)

        layout = QVBoxLayout()
        layout.addWidget(user_id_label)
        layout.addWidget(self.user_id_input)
        layout.addWidget(book_id_label)
        layout.addWidget(self.book_id_input)
        layout.addWidget(button)

        self.setLayout(layout)


    def return_book(self):
        try:
            user_id = int(self.user_id_input.text())
            book_id = int(self.book_id_input.text())

        except ValueError:
            QMessageBox.warning(self,"Error","The id must be a number")

        if self.library.return_book(user_id,book_id):
            self.library.save()
            print("Book returned successfully")
            self.book_returned.emit()
            self.close()
        else:
            QMessageBox.warning(self,"Error","Please check the id or person who borrowed the book")
            return