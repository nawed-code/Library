from PySide6.QtWidgets import QWidget,QLineEdit,QVBoxLayout,QPushButton,QLabel,QMessageBox
from PySide6.QtCore import Signal
from models.person import Person

class AddUserWindow(QWidget):

    user_added = Signal()

    def __init__(self,library):
        super().__init__()
        self.library = library

        self.setWindowTitle("Add User")
        self.resize(300,250)

        #box 
        self.layout_principal = QVBoxLayout()

        #text d'indication
        nameText = QLabel("Name :")
        lastNameText = QLabel("Last name :")
        emailText = QLabel("Email adress")

        #champt de saisie 
        self.nameLabel = QLineEdit()
        self.lastNameLabel = QLineEdit()
        self.emailLabel = QLineEdit()

        #button
        self.saveButton = QPushButton("Save",self)

        #ajoute sur la page
        self.layout_principal.addWidget(nameText)
        self.layout_principal.addWidget(self.nameLabel)

        self.layout_principal.addWidget(lastNameText)
        self.layout_principal.addWidget(self.lastNameLabel)

        self.layout_principal.addWidget(emailText)
        self.layout_principal.addWidget(self.emailLabel)
        self.layout_principal.addWidget(self.saveButton)

        self.setLayout(self.layout_principal)

        #button et méthode 
        self.saveButton.clicked.connect(self.add_user)


    #       -------------   méthodes  ----------------
    def add_user(self):
        name = self.nameLabel.text().strip()
        lastName = self.lastNameLabel.text().strip()
        email = self.emailLabel.text().strip()
        if name =="" or lastName=="" or email=="":
            QMessageBox.warning(self,"Error","You must fill in all the blanks")
            return 
        if '@' not in email:
            QMessageBox.warning(self,"Error","Invalide email adress")
            return 
        
        id = self.library.next_user_id()
        p = Person(id,lastName,name,email)
        self.library.add_user(p)
        self.library.save()
        self.user_added.emit()
        self.close()