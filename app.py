import sys
from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow

def main() -> None:
    """LLM-OCR 기반 데이터 마스킹 앱 실행"""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()