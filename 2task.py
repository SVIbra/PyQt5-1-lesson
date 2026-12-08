import sys
from PyQt5.QtWidgets import QApplication, QLabel, QLineEdit, QPushButton, QWidget, QMessageBox
from PyQt5.QtCore import Qt

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Juft sonlar")
oyna.resize(350, 300)

inp_num = QLineEdit(oyna)
inp_num.setAlignment(Qt.AlignCenter)
inp_num.setPlaceholderText("Kvadrat uzunligi")
inp_num.move(25, 20)
inp_num.resize(300, 25)
inp_num.setStyleSheet("border: none;")

text = QLabel(oyna)
text.move(120, 30)
text.resize(300, 300)

btn = QPushButton("Juft sonlarni chiqarish", oyna)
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


def juft_num():
    juft = []
    if valid_num():
        num = inp_num.text().split(" ")

        for x in num:
            if x.isdigit():
                x = int(x)
                if x % 2 == 0:
                    juft.append(str(x))

        text.setText(" ".join(juft))


btn.clicked.connect(juft_num)

oyna.show()
sys.exit(app.exec_())
