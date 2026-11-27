import sys
from ui import Ui_MainWindow
from PyQt6 import QtCore, QtMultimedia
from PyQt6.QtWidgets import QApplication, QMainWindow


class MyWidget(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


        self._audio_output = QtMultimedia.QAudioOutput()
        self._player = QtMultimedia.QMediaPlayer()
        self._player.setAudioOutput(self._audio_output)
        self._audio_output.setVolume(0.5)


        self.playBtn.clicked.connect(lambda: self.run1('1.mp3'))
        self.playBtn_2.clicked.connect(lambda: self.run1('2.mp3'))
        self.playBtn_3.clicked.connect(lambda: self.run1('3.mp3'))
        self.playBtn_4.clicked.connect(lambda: self.run1('4.mp3'))
        self.playBtn_5.clicked.connect(lambda: self.run1('5.mp3'))
        self.playBtn_6.clicked.connect(lambda: self.run1('6.mp3'))
        self.playBtn_7.clicked.connect(lambda: self.run1('7.mp3'))
    def keyPressEvent(self, event):
        if event.key() == 65:
            self.run1('1.mp3')
        if event.key() == 83:
                    self.run1('2.mp3')
        if event.key() == 68:
                    self.run1('3.mp3')
        if event.key() == 70:
                    self.run1('4.mp3')
        if event.key() == 71:
                    self.run1('5.mp3')
        if event.key() == 72:
                    self.run1('6.mp3')
        if event.key() == 74:
                    self.run1('7.mp3')


    def run1(self, filename):
        self._player.stop()
        self.load_mp3(filename)
        self._player.play()


    def load_mp3(self, filename):
        media = QtCore.QUrl.fromLocalFile(filename)
        self._player.setSource(media)
        


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyWidget()
    ex.show()
    sys.exit(app.exec())