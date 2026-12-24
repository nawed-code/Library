from PySide6.QtWidgets import QWidget, QLineEdit,QVBoxLayout,QLabel,QPushButton,QMessageBox,QHBoxLayout,QTableWidgetItem,QTableWidget,QHeaderView
from .user_management.add_user_window import AddUserWindow
from .user_management.remove_user_window import RemoveUserWindow
from .user_management.update_user_window import UpdateUserWindow
from PySide6.QtCore import Signal

class UserTab(QWidget):

    user_signal = Signal(str)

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
        self.btDeleteUser = QPushButton("Delete user",self)
        self.btUpdatUser = QPushButton("Update user")
        self.btAddUser = QPushButton("Add user",self)

        self.layoutBoutons.addWidget(self.btAddUser)
        self.layoutBoutons.addWidget(self.btDeleteUser)
        self.layoutBoutons.addWidget(self.btUpdatUser)

        self.layoutPrincipal.addLayout(self.layoutBoutons)

        #ajout à la page tous les layouts 
        self.setLayout(self.layoutPrincipal)

        #buttons et méthodes 
        self.buttonSearche.clicked.connect(self.searche_user)
        self.buttonRefresh.clicked.connect(self.load_users)
        self.btAddUser.clicked.connect(self.add_user_window)
        self.btDeleteUser.clicked.connect(self.delete_user_window)
        self.btUpdatUser.clicked.connect(self.update_user_window)
                            # --------------  méthodes ---------------

    #affiche users
    def affiche_users(self,users):
        listUser = users
        self.table.setRowCount(len(listUser))
        header = self.table.horizontalHeader()      #pour grandir la 3 ème colonne selon la taille de la fenêtre
        header.setSectionResizeMode(3, QHeaderView.Stretch)
        for i in range(len(listUser)):
            self.table.setItem(i,0,QTableWidgetItem(f"{listUser[i].get_id()}"))
            self.table.setItem(i,1,QTableWidgetItem(f"{listUser[i].get_name()}"))
            self.table.setItem(i,2,QTableWidgetItem(f"{listUser[i].get_last_name()}"))
            self.table.setItem(i,3,QTableWidgetItem(f"{listUser[i].get_email()}"))
    
    #load users
    def load_users(self):
        users = self.library.list_users()
        self.affiche_users(users)

    #searche user
    def searche_user(self):
        value = self.searcheInput.text().strip()
        if value =="":
            self.load_users()
            return 
        list_user = []
        for u in self.library.list_users():
            if value.lower() in u.get_name().lower():
                list_user.append(u)
        self.affiche_users(list_user)

    #add user window
    def add_user_window(self):
        self.user_Window = AddUserWindow(self.library)
        self.user_Window.show()
        self.user_Window.user_added.connect(self.on_user_added)
    
    #delete user window
    def delete_user_window(self):
        self.remove_user = RemoveUserWindow(self.library)
        self.remove_user.show()
        self.remove_user.user_removed.connect(self.one_user_removed)


    #update user window
    def update_user_window(self):
        self.update_user = UpdateUserWindow(self.library)
        self.update_user.show()
        self.update_user.user_updated.connect(self.one_user_updated)

    #on user added
    def on_user_added(self):
        self.load_users()
        self.user_signal.emit("userAdded")

    #one user removed
    def one_user_removed(self):
        self.load_users()
        self.user_signal.emit("userRemoved")

    #one user updated
    def one_user_updated(self):
        self.load_users()
        self.user_signal.emit("userUpdated")