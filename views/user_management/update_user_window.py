from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QLineEdit,QPushButton

class UpdateUserWindow(QWidget):

    def __init__(self, library):
        super().__init__()
        self.library = library

        self.setWindowTitle("Update User")
        self.resize(300,200)

        #box
        self.layout_principal = QVBoxLayout()

        #text d'indications
        idText = QLabel("Id :")
        nameText = QLabel("New name :")
        lastNameText = QLabel("New last name :")
        emailText = QLabel("New email adress :")

        #champ de saisi
        self.idInput= QLineEdit()
        self.nameInput = QLineEdit()
        self.lastNameInput = QLineEdit()
        self.emailInput = QLineEdit()

        #button
        self.buttonUpdate = QPushButton("Update",self)

        #ajout sur la page
        self.layout_principal.addWidget(idText)
        self.layout_principal.addWidget(self.idInput)

        self.layout_principal.addWidget(nameText)
        self.layout_principal.addWidget(self.nameInput)

        self.layout_principal.addWidget(lastNameText)
        self.layout_principal.addWidget(self.lastNameInput)

        self.layout_principal.addWidget(emailText)
        self.layout_principal.addWidget(self.emailInput)

        self.layout_principal.addWidget(self.buttonUpdate)

        self.setLayout(self.layout_principal)


