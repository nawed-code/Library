from PySide6.QtWidgets import QWidget,QHBoxLayout,QPushButton,QMessageBox,QVBoxLayout,QLabel,QLineEdit

class RemoveUserWindow(QWidget):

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
