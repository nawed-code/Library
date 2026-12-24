from PySide6.QtWidgets import QWidget,QHBoxLayout,QPushButton,QMessageBox,QVBoxLayout,QLabel,QLineEdit
from PySide6.QtCore import Signal
class RemoveUserWindow(QWidget):

    user_removed = Signal()

    def __init__(self,library):
        super().__init__()
        self.library = library

        self.setWindowTitle("Remove User")
        self.resize(300,100)

        #box 
        self.layout_principal = QVBoxLayout()

        #text et line edit
        textId = QLabel("Id :")
        self.idInput = QLineEdit()
        self.buttonRemove = QPushButton("Remove",self)

        #ajout dans la page
        self.layout_principal.addWidget(textId)
        self.layout_principal.addWidget(self.idInput)
        self.layout_principal.addWidget(self.buttonRemove)

        self.setLayout(self.layout_principal)

        # button et méthode
        self.buttonRemove.clicked.connect(self.remove_user)

    #   ------------        méthodes        ------------
    def remove_user(self):
        try:
            id = int(self.idInput.text().strip())
        except ValueError:
            QMessageBox.warning(self,"Error","Id must be a number ")
            return
        if self.library.remove_user(id):
            self.library.save()
            self.user_removed.emit()
            self.close()
        else:
            QMessageBox.warning(self,"Error","We could not find this user ! please check the id")
            return 
