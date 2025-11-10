from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QFileDialog, QListWidget
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
from typing import List, Tuple
import os

class MainWindow(QWidget):
    """
    LLM 데이터 마스킹 앱의 메인 윈도우
    """
    def __init__(self) -> None:
        """UI 구성 및 초기 설정"""
        super().__init__()

        """창 설정"""
        self.setWindowTitle("LLM-OCR기반 데이터 마스킹")
        self.setGeometry(200, 200, 1000, 700)

        # """UI 위젯 구성"""
        self.label = QLabel(self)
        # self.label.setAlignment(Qt.AlignCenter) #type: ignore
        self.label.setStyleSheet("""
            font-size: 16px;
            color: #555;
            padding: 10px;
        """)

        self.list_widget: QListWidget = QListWidget(self)
        self.list_widget.setStyleSheet("""
            font-size: 14px;
            padding: 5px;
            border-radius: 6px;
        """)

        self.btn: QPushButton = QPushButton("이미지 불러오기", self)
        self.btn.setStyleSheet("""
            padding: 8px 16px;
            background-color: #1976D2;
            color: white;
            border-radius: 6px;
            font-weight: bold;
        """)
        self.btn.clicked.connect(self.load_folder)

        layout: QVBoxLayout = QVBoxLayout()
        # layout.addWidget(self.label)
        layout.addWidget(self.list_widget)
        layout.addWidget(self.btn)
        layout.setAlignment(Qt.AlignCenter) #type: ignore
        self.setLayout(layout)


    def load_folder(self) -> None:
        """
        파일 선택 가능한 창 표시
        """
        file_paths: List[str]
        file_filter: str

        file_paths, file_filter = QFileDialog.getOpenFileNames(
            parent=self,
            caption="이미지 선택",
            directory="",
            filter="Image Files (*.png *.jpg *.jpeg *.bmp)"
        )

        self.list_widget.clear()

        if file_paths:
            for path in file_paths:
                file_name: str = os.path.basename(path)
                self.list_widget.addItem(file_name)

            self.label.setText(f"{len(file_paths)}개의 이미지를 선택했습니다")