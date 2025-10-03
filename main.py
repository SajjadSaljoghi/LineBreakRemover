from PySide6.QtWidgets import QMainWindow,QApplication,QMessageBox
from PySide6.QtCore import Qt
from functools import partial
from ui_main import Ui_form


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_form()
        self.ui.setupUi(self)
        self.ui.btn_generate.clicked.connect(partial(self.generate))
        self.ui.btn_copy.clicked.connect(partial(self.copy))

    def generate(self):
        text = self.ui.txt_before.text().replace("\n"," ")
        self.ui.txt_after.setText(text)
        self.ui.btn_copy.setEnabled(True)
    
    def copy(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.ui.txt_after.text())
        self.ui.btn_copy.setEnabled(False)
        QMessageBox.information(self,"copy","Your text has been successfully copied! You can paste it anywhere. ")
            
app = QApplication([])
main = MainWindow()
main.show()
app.exec()