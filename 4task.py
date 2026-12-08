import sys
from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QWidget

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Kalkulyator")
oyna.resize(320, 345)

lbl_text = QLabel(oyna)
lbl_text.move(10, 10)
lbl_text.resize(300, 50)
lbl_text.setStyleSheet("""
    border: 1px solid black;
    background-color: white;
    color: blue;
""")

back = QPushButton("Back", oyna)
back.move(10, 65)
back.resize(95, 50)
back.setStyleSheet("""
    QPushButton{
        background-color: lightyellow;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: orange}
    QPushButton:hover{
        background-color: white;
    }
""")

ce = QPushButton("CE", oyna)
ce.move(113, 65)
ce.resize(95, 50)
ce.setStyleSheet("""
    QPushButton{
        background-color: lightyellow;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: orange}
    QPushButton:hover{
        background-color: white;
    }
""")

c = QPushButton("C", oyna)
c.move(215, 65)
c.resize(95, 50)
c.setStyleSheet("""
    QPushButton{
        background-color: lightyellow;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: orange}
    QPushButton:hover{
        background-color: white;
    }
""")

btn7 = QPushButton("7", oyna)
btn7.move(10, 120)
btn7.resize(50, 50)
btn7.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn8 = QPushButton("8", oyna)
btn8.move(70, 120)
btn8.resize(50, 50)
btn8.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn9 = QPushButton("9", oyna)
btn9.move(135, 120)
btn9.resize(50, 50)
btn9.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn6 = QPushButton("6", oyna)
btn6.move(135, 175)
btn6.resize(50, 50)
btn6.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn5 = QPushButton("5", oyna)
btn5.move(70, 175)
btn5.resize(50, 50)
btn5.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn4 = QPushButton("4", oyna)
btn4.move(10, 175)
btn4.resize(50, 50)
btn4.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn1 = QPushButton("1", oyna)
btn1.move(10, 230)
btn1.resize(50, 50)
btn1.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn2 = QPushButton("2", oyna)
btn2.move(70, 230)
btn2.resize(50, 50)
btn2.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn3 = QPushButton("3", oyna)
btn3.move(135, 230)
btn3.resize(50, 50)
btn3.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn0 = QPushButton("0", oyna)
btn0.move(10, 285)
btn0.resize(50, 50)
btn0.setStyleSheet("""
    QPushButton{
        background-color: #87CEFA;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: blue}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_amal = QPushButton("+/-", oyna)
btn_amal.move(70, 285)
btn_amal.resize(50, 50)
btn_amal.setStyleSheet("""
    QPushButton{
        background-color: silver;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: black}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_bolish = QPushButton("/", oyna)
btn_bolish.move(200, 120)
btn_bolish.resize(50, 50)
btn_bolish.setStyleSheet("""
    QPushButton{
        background-color: #FF9999;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: red}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_kopaytma = QPushButton("*", oyna)
btn_kopaytma.move(200, 175)
btn_kopaytma.resize(50, 50)
btn_kopaytma.setStyleSheet("""
    QPushButton{
        background-color: #FF9999;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: red}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_minus = QPushButton("-", oyna)
btn_minus.move(200, 230)
btn_minus.resize(50, 50)
btn_minus.setStyleSheet("""
    QPushButton{
        background-color: #FF9999;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: red}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_plus = QPushButton("+", oyna)
btn_plus.move(200, 285)
btn_plus.resize(50, 50)
btn_plus.setStyleSheet("""
    QPushButton{
        background-color: #FF9999;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: red}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_nuqta = QPushButton(".", oyna)
btn_nuqta.move(135, 285)
btn_nuqta.resize(50, 50)
btn_nuqta.setStyleSheet("""
    QPushButton{
        background-color: silver;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: black}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_ildiz = QPushButton("√", oyna)
btn_ildiz.move(260, 120)
btn_ildiz.resize(50, 50)
btn_ildiz.setStyleSheet("""
    QPushButton{
        background-color: silver;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: black}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_daraja = QPushButton("x²", oyna)
btn_daraja.move(260, 175)
btn_daraja.resize(50, 50)
btn_daraja.setStyleSheet("""
    QPushButton{
        background-color: silver;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: black}
    QPushButton:hover{
        background-color: white;
    }
""")

btn_natija = QPushButton("=", oyna)
btn_natija.move(260, 230)
btn_natija.resize(50, 105)
btn_natija.setStyleSheet("""
    QPushButton{
        background-color: lightyellow;
        border-radius: 10px;
        border: 0.5px solid black;
        font-weight: bold;
        color: orange}
    QPushButton:hover{
        background-color: white;
    }
""")

oyna.show()
sys.exit(app.exec_())
