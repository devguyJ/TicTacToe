import sys
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QApplication, QGridLayout
import random


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.option = ["X", "O"]
        self.who_goes_next = None
        self.turn_conut = 0
        self.button1 = QPushButton("", self)
        self.button2 = QPushButton("", self)
        self.button3 = QPushButton("", self)
        self.button4 = QPushButton("", self)
        self.button5 = QPushButton("", self)
        self.button6 = QPushButton("", self)
        self.button7 = QPushButton("", self)
        self.button8 = QPushButton("", self)
        self.button9 = QPushButton("", self)
        self.state = QLabel(self)
        self.reset_button = QPushButton("Reset Game", self)
        self.grid = QGridLayout(self)
        self.button1.clicked.connect(self.button_clicked)
        self.button2.clicked.connect(self.button_clicked)
        self.button3.clicked.connect(self.button_clicked)
        self.button4.clicked.connect(self.button_clicked)
        self.button5.clicked.connect(self.button_clicked)
        self.button6.clicked.connect(self.button_clicked)
        self.button7.clicked.connect(self.button_clicked)
        self.button8.clicked.connect(self.button_clicked)
        self.button9.clicked.connect(self.button_clicked)
        self.reset_button.clicked.connect(self.reset_game)
        self.initUI()
        self.setup_game()

    def initUI(self):
        self.setGeometry(400, 400, 800, 800)
        self.grid.addWidget(self.button1, 0, 0)
        self.grid.addWidget(self.button2, 0, 1)
        self.grid.addWidget(self.button3, 0, 2)
        self.grid.addWidget(self.button4, 1, 0)
        self.grid.addWidget(self.button5, 1, 1)
        self.grid.addWidget(self.button6, 1, 2)
        self.grid.addWidget(self.button7, 2, 0)
        self.grid.addWidget(self.button8, 2, 1)
        self.grid.addWidget(self.button9, 2, 2)
        self.grid.addWidget(self.state, 3, 1)
        self.grid.addWidget(self.reset_button, 4, 1)
        self.setLayout(self.grid)
        self.setStyleSheet("""
                    QPushButton{
                font-size: 40px; 
                font-family: Arial;
                padding:50px;
                border: 3px solid;
                border-radius: 15px;           
                } 
                QLabel{ font-size: 40px; 
                font-family: Arial;
                padding:50px;
                position: center
                }
                            """)

    def setup_game(self):
        select = random.choice(self.option)
        if select == "O":
            self.who_goes_next = "O"
            self.state.setText("'O' Gets first turn")
        else:
            self.who_goes_next = "X"
            self.state.setText("'X' Gets first turn")

    def reset_game(self):
        self.clear_board()
        self.setup_game()

    def disable_board(self):
        self.button1.setEnabled(False)
        self.button2.setEnabled(False)
        self.button3.setEnabled(False)
        self.button4.setEnabled(False)
        self.button5.setEnabled(False)
        self.button6.setEnabled(False)
        self.button7.setEnabled(False)
        self.button8.setEnabled(False)
        self.button9.setEnabled(False)

    def clear_board(self):
        self.turn_conut = 0
        self.button1.setText("")
        self.button2.setText("")
        self.button3.setText("")
        self.button4.setText("")
        self.button5.setText("")
        self.button6.setText("")
        self.button7.setText("")
        self.button8.setText("")
        self.button9.setText("")
        self.state.setText("")
        self.button1.setEnabled(True)
        self.button2.setEnabled(True)
        self.button3.setEnabled(True)
        self.button4.setEnabled(True)
        self.button5.setEnabled(True)
        self.button6.setEnabled(True)
        self.button7.setEnabled(True)
        self.button8.setEnabled(True)
        self.button9.setEnabled(True)

    def who_wins(self):
        if (self.button1.text() == "X" and self.button2.text() == "X" and self.button3.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button4.text() == "X" and self.button5.text() == "X" and self.button6.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button7.text() == "X" and self.button8.text() == "X" and self.button9.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button1.text() == "X" and self.button4.text() == "X" and self.button7.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button2.text() == "X" and self.button5.text() == "X" and self.button8.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button3.text() == "X" and self.button6.text() == "X" and self.button9.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button1.text() == "X" and self.button5.text() == "X" and self.button9.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button3.text() == "X" and self.button5.text() == "X" and self.button7.text() == "X"):
            self.state.setText("X Wins")
            self.disable_board()
        elif (self.button1.text() == "O" and self.button2.text() == "O" and self.button3.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button4.text() == "O" and self.button5.text() == "O" and self.button6.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button7.text() == "O" and self.button8.text() == "O" and self.button9.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button1.text() == "O" and self.button4.text() == "O" and self.button7.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button2.text() == "O" and self.button5.text() == "O" and self.button8.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button3.text() == "O" and self.button6.text() == "O" and self.button9.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button1.text() == "O" and self.button5.text() == "O" and self.button9.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif (self.button3.text() == "O" and self.button5.text() == "O" and self.button7.text() == "O"):
            self.state.setText("O Wins")
            self.disable_board()
        elif self.turn_conut == 9:
            self.state.setText("Tie")
            self.disable_board()

    def whos_turn(self):
        if self.who_goes_next == "X":
            self.who_goes_next = "O"
            self.state.setText("O Turn")
        elif self.who_goes_next == "O":
            self.who_goes_next = "X"
            self.state.setText("X Turn")
        self.who_wins()

    def button_clicked(self):
        sender = self.sender()
        if self.who_goes_next == "X":
            sender.setText("X")
            sender.setEnabled(False)
        elif self.who_goes_next == "O":
            sender.setText("O")
            sender.setEnabled(False)
        self.turn_conut += 1
        self.whos_turn()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
