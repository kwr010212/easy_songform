import sys
from PyQt5.QtWidgets import (
     QApplication, QMainWindow, QTextEdit, QAction, QToolBar, QPushButton, QWidget, QVBoxLayout
)
from PyQt5.QtCore import Qt

# 메인 윈도우 클래스
class MainWindow(QMainWindow):
     def __init__(self):
        super().__init__()
        self.setWindowTitle("Easy Songform")
        self.setGeometry(100, 100, 800, 600)
        
        # 중앙 위젯 기본 레이아웃
        central_widget = QWidget()
        layout = QVBoxLayout()

        # 송폼 표시 영역 (가사/악보)
        self.text_area = QTextEdit()
        self.text_area.setPlaceholderText("여기에 악보를 입력하세요")
        layout.addWidget(self.text_area)

        # 메모 영역
        self.memo_area = QTextEdit()
        self.memo_area.setPlaceholderText("메모를 입력하세요")
        self.memo_area.setFixedHeight(100)
        layout.addWidget(self.memo_area)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # 상단 메뉴바 구성
        self.create_menu()
        self.create_toolbar()

     def create_menu(self):
         # 메뉴바 항목 생성
         menu = self.menuBar()
         file_menu = menu.addMenu("파일")

         open_action = QAction("열기", self)
         save_action = QAction("저장", self)
         exit_action = QAction("종료", self)
         exit_action.triggered.connect(self.close)

         file_menu.addAction(open_action)
         file_menu.addAction(save_action)
         file_menu.addAction(exit_action)

     def create_toolbar(self):
         # 상단 툴바(송폼 버튼)
        toolbar = QToolBar("Songform Tools")
        self.addToolBar(Qt.TopToolBarArea, toolbar)

        verse_btn = QPushButton("verse")
        chorus_btn = QPushButton("Chorus")
        bridge_btn = QPushButton("Bridge")

        # 버튼 클릭 시 텍스트 영역에 블록 삽입
        verse_btn.clicked.connect(lambda: self.insert_block("Verse"))
        chorus_btn.clicked.connect(lambda: self.insert_block("Chorus"))
        bridge_btn.clicked.connect(lambda: self.insert_block("Bridge"))

        toolbar.addWidget(verse_btn)
        toolbar.addWidget(chorus_btn)
        toolbar.addWidget(bridge_btn)

     def insert_block(self, block_name):
         # 송폼 블럭 삽입 기능
         cursor = self.text_area.textCursos()
         cursor.insertText(f"[{block_name}]\n")
         

#프로그램 실행 부분
if __name__=="__main__":
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())