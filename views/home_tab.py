from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class HomeTab(QWidget):

    def __init__(self,library):
        super().__init__()
        self.resize(800, 600)
        self.library = library

        #container
        layout_principale = QVBoxLayout()           
        layout_info = QVBoxLayout()
        layout_count = QHBoxLayout()
        
        #text 
        title = QLabel("Welcome to Library Management ")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""font-size:28px; font-weight:bold;""")

        discription = QLabel("Manage books, users and loans easily with PySide6")
        discription.setAlignment(Qt.AlignCenter)
        discription.setStyleSheet("""font-size:16px""")

        #   @@@@@@@@@@@@@@@@@@      counting      @@@@@@@@@@@@@@@@@@@@@@
        book_count_label = QLabel(f"📚 Books : {len(self.library.list_books())}")
        user_count_label = QLabel(f"👤 Users : {len(self.library.list_users())}")
        loan_count_label = QLabel(f"📖 Borrowed books : {len(self.library.list_loans())}")

        #image 
        image = QLabel()
        pixmap = QPixmap("resources/humain_book.jpg")
        image.setPixmap(pixmap)
        image.setPixmap(
            pixmap.scaled(600,350,Qt.KeepAspectRatio,Qt.SmoothTransformation)
        )
        image.setAlignment(Qt.AlignCenter)


        #mis en page du text
        layout_info.addWidget(title)
        layout_info.addWidget(discription)
        layout_principale.addLayout(layout_info)

        #mis en page d'image
        layout_principale.addWidget(image)

        #mis en page de nombre de livre
        layout_count.addWidget(book_count_label)
        layout_count.addWidget(user_count_label)
        layout_count.addWidget(loan_count_label)
        layout_count.setAlignment(Qt.AlignCenter)

        layout_principale.addLayout(layout_count)
        self.setLayout(layout_principale)