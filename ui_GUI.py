# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUIHldgch.ui'
##
## Created by: Qt User Interface Compiler version 6.5.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QStatusBar, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(650, 533)
        MainWindow.setFocusPolicy(Qt.NoFocus)
        MainWindow.setStyleSheet(u"\n"
"border-radius: 15px;")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(0, 0, 650, 511))
        self.frame.setStyleSheet(u"border-radius: 30px;\n"
"background-color:white\n"
";\n"
"")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(10, 0, 631, 501))
        self.label.setAutoFillBackground(False)
        self.label.setStyleSheet(u"border-radius: 25px;\n"
"border-color: black;\n"
"border: 5px solid black;\n"
"background-color: rgb(240, 240, 240);")
        self.label.setScaledContents(True)
        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(30, 20, 81, 31))
        self.label_2.setStyleSheet(u"color: rgb(18, 112, 73);\n"
"background-color: rgb(240, 240, 240);\n"
"font: 700 20pt \"Arial\";\n"
"")
        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(110, 20, 271, 16))
        self.label_3.setStyleSheet(u"background-color: rgb(240, 240, 240);\n"
"font: 700 9pt \"Arial\";\n"
"")
        self.label_4 = QLabel(self.frame)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(110, 40, 151, 16))
        self.label_4.setStyleSheet(u"color: rgb(208, 208, 208);\n"
"font: 9pt \"Arial\";\n"
"background-color: rgb(240, 240, 240);")
        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setGeometry(QRect(30, 70, 591, 341))
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frame_2.sizePolicy().hasHeightForWidth())
        self.frame_2.setSizePolicy(sizePolicy)
        self.frame_2.setStyleSheet(u"background-color: black;\n"
"border-radius:7px;\n"
"\n"
"")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.webcam = QLabel(self.frame_2)
        self.webcam.setObjectName(u"webcam")
        self.webcam.setGeometry(QRect(0, 0, 591, 341))
        self.webcam.setStyleSheet(u"/*border-image: url(:/newPrefix/GUI/webcam.jpeg) 0 0 0 0 stretch stretch;\n"
"background-image: url(:/newPrefix/GUI/webcam.jpeg) ;*/\n"
"\n"
"                         \n"
"QLabel {\n"
"    border-radius: 7px;\n"
"    background-color: transparent;\n"
"}\n"
"QLabel::scaledContents {\n"
"    border-radius: 7px;\n"
"}\n"
"")
        self.webcam.setPixmap(QPixmap(u":/newPrefix/GUI/webcam.jpeg"))
        self.webcam.setScaledContents(True)
        self.start = QPushButton(self.frame)
        self.start.setObjectName(u"start")
        self.start.setGeometry(QRect(280, 420, 31, 31))
        self.start.setStyleSheet(u"color: black;\n"
"background-color: white;\n"
"border-radius: 15px;\n"
"\n"
"")
        icon = QIcon()
        icon.addFile(u":/newPrefix/GUI/video-camera.png", QSize(), QIcon.Normal, QIcon.Off)
        self.start.setIcon(icon)
        self.start.setIconSize(QSize(14, 14))
        self.stop = QPushButton(self.frame)
        self.stop.setObjectName(u"stop")
        self.stop.setGeometry(QRect(340, 420, 31, 31))
        self.stop.setStyleSheet(u"color: black;\n"
"background-color: white;\n"
"border-radius: 15px;\n"
"\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/newPrefix/GUI/stop.png", QSize(), QIcon.Normal, QIcon.Off)
        self.stop.setIcon(icon1)
        self.stop.setIconSize(QSize(14, 14))
        self.logout = QPushButton(self.frame)
        self.logout.setObjectName(u"logout")
        self.logout.setGeometry(QRect(540, 30, 81, 31))
        self.logout.setStyleSheet(u"color: white;\n"
"background-color: BLACK;\n"
"font: 700 9pt \"Arial\";\n"
"border-radius: 7px;\n"
"\n"
"\n"
"")
        self.logout.setIconSize(QSize(14, 14))
        self.label_7 = QLabel(self.frame)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(280, 460, 41, 16))
        self.label_7.setAutoFillBackground(False)
        self.label_7.setStyleSheet(u"background-color:rgb(240, 240, 240);")
        self.label_8 = QLabel(self.frame)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(340, 460, 31, 16))
        self.label_8.setAutoFillBackground(False)
        self.label_8.setStyleSheet(u"background-color:rgb(240, 240, 240);")
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText("")
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"facio", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Face Detection & Recognition App", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Security System", None))
        self.webcam.setText("")
        self.start.setText("")
        self.stop.setText("")
        self.logout.setText(QCoreApplication.translate("MainWindow", u"Log out ", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u" Cam", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u" Stop", None))
    # retranslateUi

