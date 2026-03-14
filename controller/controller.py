from PyQt6 import QtWidgets

class loginController:
    def __init__(self,window,model):
        self.window=window
        self.model=model
        self.window.login_btn.clicked.connect(self.handle_login)

    def handle_login(self):
        user=self.window.usuario_txt.text()
        passw=self.window.pass_txt.text()
        if user=="admin" and passw=="wasd":
            self.window.login_succesful.emit()
        else:
            QtWidgets.QMessageBox.warning(self.window,"Login","Login Equivocado")

class menuu:
    def __init__(self,window,model):
        self.window=window
        self.model=model
        self.window.btn_renta.clicked.connect(self.renta)

    def renta(self):
        self.window.renta.emit()

class reporte_switch:
    def __init__(self,window,model):
        self.window=window
        self.model=model
        self.window.btn_reportes.clicked.connect(self.rep_switch)

    def rep_switch(self):
        self.window.switch_rep.emit()

class return_renta:
    def __init__(self,window,model):
        self.window=window
        self.model=model
        self.window.btn_regresar1.clicked.connect(self.menu_return)

    def menu_return(self):
        self.window.return_menu.emit()

class return_rep:
    def __init__(self,window,model):
        self.window=window
        self.model=model
        self.window.btn_regresar.clicked.connect(self.menu_again)

    def menu_again(self):
        self.window.back_menu.emit()