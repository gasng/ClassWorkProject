# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGroupBox, QHBoxLayout,
    QLabel, QMainWindow, QScrollArea, QSizePolicy,
    QSlider, QSpacerItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(437, 527)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.SettingsScrollArea = QScrollArea(self.centralwidget)
        self.SettingsScrollArea.setObjectName(u"SettingsScrollArea")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.SettingsScrollArea.sizePolicy().hasHeightForWidth())
        self.SettingsScrollArea.setSizePolicy(sizePolicy)
        self.SettingsScrollArea.setMinimumSize(QSize(180, 0))
        self.SettingsScrollArea.setMaximumSize(QSize(250, 16777215))
        self.SettingsScrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 196, 513))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.SignalGB = QGroupBox(self.scrollAreaWidgetContents)
        self.SignalGB.setObjectName(u"SignalGB")
        self.SignalGB.setMaximumSize(QSize(10000, 10000))
        self.horizontalLayout_2 = QHBoxLayout(self.SignalGB)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.FreqNameLabel = QLabel(self.SignalGB)
        self.FreqNameLabel.setObjectName(u"FreqNameLabel")

        self.horizontalLayout_2.addWidget(self.FreqNameLabel)

        self.FreqSlider = QSlider(self.SignalGB)
        self.FreqSlider.setObjectName(u"FreqSlider")
        self.FreqSlider.setMinimum(1)
        self.FreqSlider.setMaximum(100)
        self.FreqSlider.setValue(25)
        self.FreqSlider.setOrientation(Qt.Horizontal)
        self.FreqSlider.setTickPosition(QSlider.TicksBelow)
        self.FreqSlider.setTickInterval(10)

        self.horizontalLayout_2.addWidget(self.FreqSlider)

        self.FreqValueLabel = QLabel(self.SignalGB)
        self.FreqValueLabel.setObjectName(u"FreqValueLabel")

        self.horizontalLayout_2.addWidget(self.FreqValueLabel)

        self.FreqUnitLabel = QLabel(self.SignalGB)
        self.FreqUnitLabel.setObjectName(u"FreqUnitLabel")

        self.horizontalLayout_2.addWidget(self.FreqUnitLabel)


        self.verticalLayout_2.addWidget(self.SignalGB)

        self.VizualizationGB = QGroupBox(self.scrollAreaWidgetContents)
        self.VizualizationGB.setObjectName(u"VizualizationGB")
        self.verticalLayout_3 = QVBoxLayout(self.VizualizationGB)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.AmpSpecterCB = QCheckBox(self.VizualizationGB)
        self.AmpSpecterCB.setObjectName(u"AmpSpecterCB")

        self.verticalLayout_3.addWidget(self.AmpSpecterCB)

        self.PhaseSpecterCB = QCheckBox(self.VizualizationGB)
        self.PhaseSpecterCB.setObjectName(u"PhaseSpecterCB")

        self.verticalLayout_3.addWidget(self.PhaseSpecterCB)


        self.verticalLayout_2.addWidget(self.VizualizationGB)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.SettingsScrollArea.setWidget(self.scrollAreaWidgetContents)

        self.horizontalLayout.addWidget(self.SettingsScrollArea)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.PlotLayout = QVBoxLayout()
        self.PlotLayout.setObjectName(u"PlotLayout")

        self.horizontalLayout.addLayout(self.PlotLayout)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"HarmonicViewer", None))
        self.SignalGB.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u0441\u0438\u0433\u043d\u0430\u043b\u0430", None))
        self.FreqNameLabel.setText(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u0441\u0442\u043e\u0442\u0430:", None))
        self.FreqValueLabel.setText("")
        self.FreqUnitLabel.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0446", None))
        self.VizualizationGB.setTitle(QCoreApplication.translate("MainWindow", u"\u0412\u0438\u0434\u044b \u0432\u0438\u0437\u0443\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.AmpSpecterCB.setText(QCoreApplication.translate("MainWindow", u"\u0410\u043c\u043f\u043b\u0438\u0442\u0443\u0434\u043d\u044b\u0439 \u0441\u043f\u0435\u043a\u0442\u0440", None))
        self.PhaseSpecterCB.setText(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u0437\u043e\u0432\u044b\u0439 \u0441\u043f\u0435\u043a\u0442\u0440", None))
    # retranslateUi

