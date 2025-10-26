# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'alert-windowTVgmZF.ui'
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
        MainWindow.resize(302, 317)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(0, 0, 301, 291))
        self.frame.setStyleSheet(u"background-color: rgb(0, 85, 0);\n"
"\n"
"border-radius:7px;")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.alertwindow = QLabel(self.frame)
        self.alertwindow.setObjectName(u"alertwindow")
        self.alertwindow.setGeometry(QRect(0, 0, 301, 291))
        self.alertwindow.setStyleSheet(u"border-image:url(:/newPrefix/GUI/alert-win.png);\n"
"border-radius: 7px;\n"
"\n"
"")
        self.btn_close = QPushButton(self.frame)
        self.btn_close.setObjectName(u"btn_close")
        self.btn_close.setGeometry(QRect(130, 180, 51, 20))
        self.btn_close.setStyleSheet(u"background-color:#127049;\n"
"color: white;\n"
"font: 10pt \"Segoe UI\";")
        self.lbl_name = QLabel(self.frame)
        self.lbl_name.setObjectName(u"lbl_name")
        self.lbl_name.setGeometry(QRect(90, 139, 131, 21))
        self.lbl_name.setStyleSheet(u"\n"
"color: rgb(255, 60, 0);\n"
"font-family: \"Arial Black\";\n"
"font-weight: bold;\n"
"font-size: 8pt;\n"
"background-color: #127049;\n"
"qproperty-alignment: 'AlignCenter';")
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusBar = QStatusBar(MainWindow)
        self.statusBar.setObjectName(u"statusBar")
        MainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.alertwindow.setText("")
        self.btn_close.setText(QCoreApplication.translate("MainWindow", u"close", None))
        self.lbl_name.setText("")
    # retranslateUi

