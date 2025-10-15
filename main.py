import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt

# 메인 윈도우 클래스
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Easy Songform")
        self.setGeometry(100, 100, 600, 400)
        
        label = QLabel("Easy Songform - GUI Test", self)
        label.setAlignment(Qt.AlignCenter)
        label.setGeometry(0, 0, 600, 400)

#프로그램 실행 부분
if __name__=="__main__":
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())
