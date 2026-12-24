from PySide6.QtWidgets import QWidget,QLineEdit,QVBoxLayout,QPushButton,QLabel


class AddUserWindow(QWidget):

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
        emailText = QLabel("Email address")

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
