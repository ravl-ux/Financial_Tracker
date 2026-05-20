from PySide6.QtWidgets import QWidget, QGridLayout, QPushButton, QMainWindow, QApplication
import sys

class GuiWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        

    def create_main_gui(self):
        self.showMaximized()
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QGridLayout()
        main_widget.setLayout(main_layout)
        home = QPushButton('Home')
        stats = QPushButton('Stats')
        accounts = QPushButton('Accounts')
        options = QPushButton('Options')
        add_mov = QPushButton('Add Movement')
        main_layout.addWidget(home,3,0)
        main_layout.addWidget(stats,3,1)    
        main_layout.addWidget(accounts,3,2)
        main_layout.addWidget(options,3,3)
        main_layout.addWidget(add_mov,0,1,1,3)


if __name__ == '__main__':
    client = QApplication(sys.argv)
    mw = GuiWindow()
    mw.create_main_gui()
    sys.exit(client.exec())










