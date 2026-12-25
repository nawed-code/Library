from models.library import Library

import sys
from PySide6.QtWidgets import QApplication
from views.main_window import MainWindow

def main():
    
    # ----------  bibliothèque  ------------- 
    library = Library()
    library.load()
    
    # ---------- partie PySide6 ---------------

    app = QApplication(sys.argv)
    window = MainWindow(library)
    window.show()
    app.exec()     #lance la boucle Qt (Tant que la fenêtre existe)
    

    

if __name__ == "__main__":
    main()