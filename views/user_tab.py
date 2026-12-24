from PySide6.QtWidgets import QWidget, QLineEdit,QVBoxLayout,QLabel,QPushButton,QMessageBox,QHBoxLayout,QTableWidgetItem,QTableWidget


class UserTab(QWidget):

    def __init__(self,library):
        super().__init__()

        self.setWindowTitle("User Management")
        self.resize(800, 600)
        self.library = library

        # Box 
        self.layoutPrincipal = QVBoxLayout()
        self.table = QTableWidget()
        self.layoutSearche = QHBoxLayout()
        self.layoutBoutons = QHBoxLayout()

        #table
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Id","Name","Last name","Email"])
        self.layoutPrincipal.addWidget(self.table)
        self.load_users()

        #searche bar
        findUser = QLabel("Find user :")
        self.searcheInput = QLineEdit()
        self.buttonSearche = QPushButton("Searche",self)
        self.buttonRefresh = QPushButton("Refresh",self)

        self.layoutSearche.addWidget(findUser)
        self.layoutSearche.addWidget(self.searcheInput)
        self.layoutSearche.addWidget(self.buttonSearche)
        self.layoutSearche.addWidget(self.buttonRefresh)

        self.layoutPrincipal.addLayout(self.layoutSearche)

        #buttons 
        self.btChangeName = QPushButton("Change name",self)
        self.btChangeLastName = QPushButton("Change Lastname",self)
        self.btChangeEmail = QPushButton("Change Email")

        self.layoutBoutons.addWidget(self.btChangeName)
        self.layoutBoutons.addWidget(self.btChangeLastName)
        self.layoutBoutons.addWidget(self.btChangeEmail)

        self.layoutPrincipal.addLayout(self.layoutBoutons)

        #ajout à la page tous les layouts 
        self.setLayout(self.layoutPrincipal)


                            # --------------  méthodes ---------------

    #affiche users
    def affiche_users(self,users):
        listUser = users
        self.table.setRowCount(len(listUser))
        for i in range(len(listUser)):
            self.table.setItem(i,0,QTableWidgetItem(f"{listUser[i].get_id()}"))
            self.table.setItem(i,1,QTableWidgetItem(f"{listUser[i].get_name()}"))
            self.table.setItem(i,2,QTableWidgetItem(f"{listUser[i].get_last_name()}"))
            self.table.setItem(i,3,QTableWidgetItem(f"{listUser[i].get_email()}"))
    
    #load users
    def load_users(self):
        users = self.library.list_users()
        self.affiche_users(users)


