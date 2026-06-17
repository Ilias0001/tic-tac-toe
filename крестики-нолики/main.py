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

l_up_l = ''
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

l_up = QLabel(l_up_l)
l_up.hide()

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

btns = [btn1_l1,btn2_l1,btn3_l1,btn1_l2,btn2_l2,btn3_l2,btn1_l3,btn2_l3,btn3_l3]

main_l = QVBoxLayout()
main_l.addWidget(l_up)
main_l.addLayout(l1)
main_l.addLayout(l2)
main_l.addLayout(l3)

win.setLayout(main_l)

def who_wins():
    print('в go ' + str(go))
    if go == '0':
        l_up.show()
        l_up.setText('x win!')
    elif go == 'x':
        l_up.show()
        l_up.setText('0 win!')
    elif go == 'нечья':
        l_up.show()
        l_up.setText("нечья")
    else:
        print('')

def stop_btns():
    global btns
    for btn in btns:
        btn.setEnabled(False)
    who_wins()

def check_win():#.text()
    global go
    #x! - горизонталь.
    if btn1_l1.text() == btn2_l1.text() == btn3_l1.text() == 'x':
        print('win x')
        stop_btns()
    elif btn1_l2.text() == btn2_l2.text() == btn3_l2.text() == 'x':
        print('win x')
        stop_btns()
    elif btn1_l3.text() == btn2_l3.text() == btn3_l3.text() == 'x':
        print('win x')
        stop_btns()
    #x! - ветикаль.
    elif btn1_l1.text() == btn1_l2.text() == btn1_l3.text() == 'x':
        print('win x')
        stop_btns()
    elif btn2_l1.text() == btn2_l2.text() == btn2_l3.text() == 'x':
        print('win x')
        stop_btns()
    elif btn3_l1.text() == btn3_l2.text() == btn3_l3.text() == 'x':
        print('win x')
        stop_btns()
    #x! - наискасок
    elif btn1_l1.text() == btn2_l2.text() == btn3_l3.text() == 'x':
        print('win x')
        stop_btns()
    elif btn3_l1.text() == btn2_l2.text() == btn1_l3.text() == 'x':
        print('win x')
        stop_btns()
    #0! - горизонталь
    elif btn1_l1.text() == btn2_l1.text() == btn3_l1.text() == '0':
        print('win 0')
        stop_btns()
    elif btn1_l2.text() == btn2_l2.text() == btn3_l2.text() == '0':
        print('win 0')
        stop_btns()
    elif btn1_l3.text() == btn2_l3.text() == btn3_l3.text() == '0':
        print('win 0')
        stop_btns()
    #0! - вертикаль
    elif btn1_l1.text() == btn1_l2.text() == btn1_l3.text() == '0':
        print('win 0')
        stop_btns()
    elif btn2_l1.text() == btn2_l2.text() == btn2_l3.text() == '0':
        print('win 0')
        stop_btns()
    elif btn3_l1.text() == btn3_l2.text() == btn3_l3.text() == '0':
        print('win 0')
        stop_btns()
    #0! - наискасок
    elif btn1_l1.text() == btn2_l2.text() == btn3_l3.text() == '0':
        print('win 0')
        stop_btns()
    elif btn3_l1.text() == btn2_l2.text() == btn1_l3.text() == '0':
        print('win 0')
        stop_btns()
    elif btn1_l1 != '' and btn2_l1 != '' and btn3_l1 != '' and btn1_l2 != '' and btn2_l2 != '' and btn3_l2 != '' and btn2_l3 != '' and btn3_l3 != '':
        print('ничья!')
        stop_btns()
        go = 'нечья'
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
    check_win()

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
