# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main.ui'
##
## Created by: Qt User Interface Compiler version 6.5.3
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_form(object):
    def setupUi(self, form):
        if not form.objectName():
            form.setObjectName(u"form")
        form.resize(470, 425)
        self.btn_generate = QPushButton(form)
        self.btn_generate.setObjectName(u"btn_generate")
        self.btn_generate.setGeometry(QRect(90, 370, 81, 41))
        self.btn_copy = QPushButton(form)
        self.btn_copy.setObjectName(u"btn_copy")
        self.btn_copy.setEnabled(False)
        self.btn_copy.setGeometry(QRect(310, 370, 81, 41))
        self.widget = QWidget(form)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(12, 10, 451, 351))
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.txt_before = QLineEdit(self.widget)
        self.txt_before.setObjectName(u"txt_before")
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.txt_before.sizePolicy().hasHeightForWidth())
        self.txt_before.setSizePolicy(sizePolicy)
        self.txt_before.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)

        self.horizontalLayout.addWidget(self.txt_before)

        self.txt_after = QLineEdit(self.widget)
        self.txt_after.setObjectName(u"txt_after")
        sizePolicy.setHeightForWidth(self.txt_after.sizePolicy().hasHeightForWidth())
        self.txt_after.setSizePolicy(sizePolicy)
        self.txt_after.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)
        self.txt_after.setReadOnly(True)

        self.horizontalLayout.addWidget(self.txt_after)


        self.retranslateUi(form)

        QMetaObject.connectSlotsByName(form)
    # setupUi

    def retranslateUi(self, form):
        form.setWindowTitle(QCoreApplication.translate("form", u"Line Break Remover", None))
        self.btn_generate.setText(QCoreApplication.translate("form", u"generate", None))
        self.btn_copy.setText(QCoreApplication.translate("form", u"copy", None))
        self.txt_before.setText("")
    # retranslateUi

