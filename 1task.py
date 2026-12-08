import sys
from PyQt5.QtWidgets import QApplication, QLabel, QLineEdit, QPushButton, QWidget, QMessageBox
from PyQt5.QtCore import Qt

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("KV chizish")
oyna.resize(350, 300)

inp_num = QLineEdit(oyna)
inp_num.setAlignment(Qt.AlignCenter)
inp_num.setPlaceholderText("Kvadrat uzunligi")
inp_num.move(25, 20)
inp_num.resize(300, 25)
inp_num.setStyleSheet("border: none;")

text = QLabel(oyna)
text.move(140, 50)
text.resize(300, 300)

btn = QPushButton("Kvadrat chiqarish", oyna)
btn.setStyleSheet("""
    QPushButton{
        background-color: blue;
        color: white;
        border-radius: 10px;}
    QPushButton:hover{
        background-color: red;}
        """)
btn.move(70, 60)
btn.resize(200, 40)


def valid_num():
    num = inp_num.text()
    if len(num) == 0:
        QMessageBox().warning(oyna, "Warning", "Maydon bo'sh")
        return False
    return True


def valid_isdigit():
    num = inp_num.text()
    if not num.isdigit():
        QMessageBox().warning(oyna, "Warning", "Raqam kiriting")
        return False
    return True


def print_kv():
    kv = []
    if valid_num() and valid_isdigit():
        num = int(inp_num.text())

        for x in range(num):
            kv.append("* " * num + "\n")

        text.setText("".join(kv))


btn.clicked.connect(print_kv)

oyna.show()
sys.exit(app.exec_())
