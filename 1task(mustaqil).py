from PyQt5.QtWidgets import QLineEdit, QPushButton, QApplication, QWidget, QLabel, QMessageBox
import sys

contacts = {}

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Info")
oyna.resize(300, 150)

lbl_first_name = QLabel("First name:", oyna)
lbl_first_name.move(10, 10)
lbl_last_name = QLabel("Last name:", oyna)
lbl_last_name.move(10, 40)
lbl_num = QLabel("Phone number:", oyna)
lbl_num.move(10, 70)
inp_first_name = QLineEdit(oyna)
inp_first_name.setPlaceholderText("Name")
inp_first_name.move(100, 10)
inp_last_name = QLineEdit(oyna)
inp_last_name.setPlaceholderText("Surname")
inp_last_name.move(100, 40)
inp_num = QLineEdit(oyna)
inp_num.setPlaceholderText("Phone number")
inp_num.move(100, 70)

bnt = QPushButton("Add contact", oyna)
bnt.move(10, 105)
bnt.resize(227, 30)
bnt.setStyleSheet("""
    QPushButton {
        background-color: blue;
        color: white;
        border-radius: 10px;
    }

    QPushButton:hover {
        background-color: red;
    }
""")

def valid_name():
    name = inp_first_name.text()
    if len(name) == 0:
        QMessageBox().warning(oyna, "Warning!", "The name field is empty!")
        return False
    return True

def valid_surname():
    surname = inp_last_name.text()
    if len(surname) == 0:
        QMessageBox().warning(oyna, "Warning!", "The surname field is empty!")
        return False
    return True

def valid_num():
    ph_num = inp_num.text()
    if len(ph_num) == 0:
        QMessageBox().warning(oyna, "Warning!", "The phone number field is empty!")
        return False
    return True

def check():
    global contacts
    if valid_name() and valid_surname() and valid_num():
        if contacts:
            if inp_first_name.text() == contacts["Name"] or inp_num.text() == contacts["Phone number"]:
                QMessageBox().warning(oyna, "Warning!", "Ism yoki raqam mavjud")
            else:
                contacts.update({"Name": inp_first_name.text(
                ), "Surname": inp_last_name.text(), "Phone number": inp_num.text()})
                QMessageBox().about(oyna, "Add", "Qo'shildi!")
        else:
            contacts.update({"Name": inp_first_name.text(
            ), "Surname": inp_last_name.text(), "Phone number": inp_num.text()})
            QMessageBox().about(oyna, "Add", "Qo'shildi!")


bnt.clicked.connect(check)

oyna.show()
sys.exit(app.exec_())
