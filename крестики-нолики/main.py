from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtWidgets import(
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
)
app = QApplication([])
font = QFont("Arial", 100)
app.setFont(font)
win = QWidget()

win.setWindowIcon(QIcon('иконка.png'))
win.setStyleSheet('background-color:rgb(243, 244, 255);')
win.resize(1000,1000)
win.setWindowTitle('крестики-нолики')

a = 0
go = '0'

a_btn1_l1 = ''
a_btn2_l1 = ''
a_btn3_l1 = ''

a_btn1_l2 = ''
a_btn2_l2 = ''
a_btn3_l2 = ''

a_btn1_l3 = ''
a_btn2_l3 = ''
a_btn3_l3 = ''

l1 = QHBoxLayout()
btn1_l1 = QPushButton(a_btn1_l1)
btn2_l1 = QPushButton(a_btn2_l1)
btn3_l1 = QPushButton(a_btn3_l1)
l1.addWidget(btn1_l1)
l1.addWidget(btn2_l1)
l1.addWidget(btn3_l1)

l2 = QHBoxLayout()
btn1_l2 = QPushButton(a_btn1_l2)
btn2_l2 = QPushButton(a_btn2_l2)
btn3_l2 = QPushButton(a_btn3_l2)
l2.addWidget(btn1_l2)
l2.addWidget(btn2_l2)
l2.addWidget(btn3_l2)

l3 = QHBoxLayout()
btn1_l3 = QPushButton(a_btn1_l3)
btn2_l3 = QPushButton(a_btn2_l3)
btn3_l3 = QPushButton(a_btn3_l3)
l3.addWidget(btn1_l3)
l3.addWidget(btn2_l3)
l3.addWidget(btn3_l3)

main_l = QVBoxLayout()
main_l.addLayout(l1)
main_l.addLayout(l2)
main_l.addLayout(l3)

win.setLayout(main_l)

def win():#.text()
    #x!
    if btn1_l1.text() == 'x' and btn2_l1.text() == 'x' and btn3_l1.text() == 'x':
        print('win x')
    elif btn1_l2.text() == 'x' and btn2_l2.text() == 'x' and btn3_l2.text() == 'x':
        print('win x')
    elif btn1_l3.text() == 'x' and btn2_l3.text() == 'x' and btn3_l3.text() == 'x':
        print('win x')
    else:
        print('продолжить!')

def click(btn):
    global go
    if btn.text() == '':
        print(str(btn) + 'нету текста')
        if go == '0':
            print('0')
            btn.setText('0')
            go = 'x'
        elif go == 'x':
            print('x')
            btn.setText('x')
            go = '0'
        else:
            print('ОШИБКА')
    elif btn.text() != '':
        print(str(btn) + 'текст!')
    else:
            print('ОШИБКА')
    #win()

#подписки
btn1_l1.clicked.connect(lambda:click(btn1_l1))
btn2_l1.clicked.connect(lambda:click(btn2_l1))
btn3_l1.clicked.connect(lambda:click(btn3_l1))

btn1_l2.clicked.connect(lambda:click(btn1_l2))
btn2_l2.clicked.connect(lambda:click(btn2_l2))
btn3_l2.clicked.connect(lambda:click(btn3_l2))

btn1_l3.clicked.connect(lambda:click(btn1_l3))
btn2_l3.clicked.connect(lambda:click(btn2_l3))
btn3_l3.clicked.connect(lambda:click(btn3_l3))

#end
win.show()
app.exec_()