from PySide6.QtWidgets import QApplication, QPushButton, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QFrame
from PySide6.QtCore import QSize
import sys
from color import Color

class ClientMainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

    def init_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        grid = QGridLayout()
        central.setLayout(grid)

        black = QWidget()
        blue = QWidget()
        yellow = QWidget()
        red = QWidget()
        pink = QWidget()
        green = QWidget()

        black.setStyleSheet("background:black;")
        blue.setStyleSheet("background:blue;")
        yellow.setStyleSheet("background:yellow;")
        red.setStyleSheet("background:red;")
        pink.setStyleSheet("background:pink;")
        green.setStyleSheet("background:green;")

        # nero a sinistra
        grid.addWidget(black, 0, 0, 3, 1)

        # colonna centrale
        grid.addWidget(blue, 0, 1)
        grid.addWidget(yellow, 1, 1)
        grid.addWidget(red, 2, 1)

        # rosa a destra
        grid.addWidget(pink, 0, 2, 3, 1)

        # verde sotto tutto
        grid.addWidget(green, 3, 0, 1, 3)

        self.showMaximized()
    



        
        


        

        









if __name__ == '__main__':
    client = QApplication(sys.argv)
    mw = ClientMainWindow()
    mw.init_ui()
    sys.exit(client.exec())