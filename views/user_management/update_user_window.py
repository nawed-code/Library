from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QLineEdit,QPushButton,QMessageBox
from PySide6.QtCore import Signal
class UpdateUserWindow(QWidget):

    user_updated = Signal()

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

        #button et méthode
        self.buttonUpdate.clicked.connect(self.update_user)

    def update_user(self):
        try:
            id = int(self.idInput.text().strip())
        except ValueError:
            QMessageBox.warning(self,"Error","Id must be a number")
            return 
        name = self.nameInput.text().strip()
        lastName = self.lastNameInput.text().strip()
        email = self.emailInput.text().strip()
        if name=="" or lastName=="" or email =="":
            QMessageBox.warning(self,"Error","All the blanks must be filled in")
            return 
        if '@' not in email :
            QMessageBox.warning(self,"Error","Email adress invalide")
            return
        if self.library.update_user(id,name,lastName,email) is not True:
            QMessageBox.warning(self,"Error","We could not update the user")
            return
        self.library.save()
        self.user_updated.emit()
        self.close()




        
