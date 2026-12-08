import sys
from PyQt5.QtWidgets import QApplication, QLabel, QTextEdit, QPushButton, QWidget, QMessageBox

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Juft sonlar")
oyna.resize(350, 300)

inp_text = QTextEdit(oyna)
inp_text.move(25, 20)
inp_text.resize(300, 150)
inp_text.setStyleSheet("border: none;")

lbl_soz = QLabel("So'zlar soni:", oyna)
lbl_soz.move(23, 35)
lbl_soz.resize(300, 300)

lbl_xarf = QLabel("Harflar soni:", oyna)
lbl_xarf.move(23, 55)
lbl_xarf.resize(300, 300)

lbl_belgi = QLabel("Belgilar soni:", oyna)
lbl_belgi.move(23, 75)
lbl_belgi.resize(300, 300)

prt_soz = QLabel(oyna)
prt_soz.move(105, 35)
prt_soz.resize(300, 300)

prt_xarf = QLabel(oyna)
prt_xarf.move(105, 55)
prt_xarf.resize(300, 300)

prt_belgi = QLabel(oyna)
prt_belgi.move(105, 75)
prt_belgi.resize(300, 300)

btn = QPushButton("Hisoblash", oyna)
btn.setStyleSheet("""
    QPushButton{
        background-color: blue;
        color: white;
        border-radius: 10px;}
    QPushButton:hover{
        background-color: red;}
        """)
btn.move(25, 240)
btn.resize(300, 40)


def valid_text():
    num = inp_text.toPlainText()

    if len(num.strip()) == 0:
        QMessageBox.warning(oyna, "Warning", "Maydon bo'sh")
        return False

    return True


def show_res():
    soz = inp_text.toPlainText()
    if valid_text():
        prt_soz.setText(str(len(soz.split())))
        cnt = 0
        cnt1 = 0
        for x in soz:
            if x.isalpha():
                cnt += 1
        prt_xarf.setText(str(cnt))
        for x in soz:
            cnt1 += 1
        prt_belgi.setText(str(cnt1))


btn.clicked.connect(show_res)
oyna.show()
sys.exit(app.exec_())
