from PyQt6 import QtWidgets, uic
import sys
from PyQt6.QtCore import pyqtSignal
from controller.controller import loginController, menuu, reporte_switch, return_renta ,return_rep

#Are you looking for magic?

class Login(QtWidgets.QDialog):
    login_succesful=pyqtSignal()
    
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/login.ui",self)
        self.controller=loginController(self,self)

class menu(QtWidgets.QMainWindow):
    renta=pyqtSignal()
    switch_rep=pyqtSignal()
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/menu.ui",self)
        self.controller=menuu(self,self)
        self.awd=reporte_switch(self,self)

class venta(QtWidgets.QMainWindow):
    return_menu=pyqtSignal()
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/venta.ui",self)
        self.controller=return_renta(self,self)

class reportes(QtWidgets.QMainWindow):
    back_menu=pyqtSignal()
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/reportes.ui",self)
        self.controller=return_rep(self,self)

class appManager:
    def __init__(self):
        self.login_window=Login()
        self.menu_window=menu()
        self.renta_window=venta()
        self.reportes_window=reportes()
        self.login_window.show()
        self.login_window.login_succesful.connect(self.show_menu_window)
        self.menu_window.renta.connect(self.show_renta_window)
        self.menu_window.switch_rep.connect(self.show_rep_window)
        self.renta_window.return_menu.connect(self.show_menu_window)
        self.reportes_window.back_menu.connect(self.show_menu_window)

    def show_menu_window(self):
        self.menu_window.show()
        self.login_window.close()
        self.renta_window.close()
        self.reportes_window.close()
    def show_renta_window(self):
        self.renta_window.show()
        self.menu_window.close()

    def show_rep_window(self):
        self.reportes_window.show()
        self.menu_window.close()

app= QtWidgets.QApplication(sys.argv)
manager=appManager()
sys.exit(app.exec())