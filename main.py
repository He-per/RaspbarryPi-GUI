import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from helper_ui import Ui_MainWindow  # pyuic6로 변환된 파일

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.show()
        # self.showFullScreen()  # 전체 화면으로 띄우기

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    sys.exit(app.exec())
