import sys

from PySide6 import QtGui
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QMainWindow,
                               QApplication, 
                               QPushButton, 
                               QWidget, 
                               QHBoxLayout,
                               QVBoxLayout, 
                               QSplitter, QSlider)

from src.harm_view.ui.main_window_ui import Ui_MainWindow

import pyqtgraph as pg
import numpy as np


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #С
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.signal_plot_widget = pg.PlotWidget()
        self.signal_plot_widget.setBackground(None)
        self.ui.PlotLayout.addWidget(self.signal_plot_widget)
        
        self.amp_specter_plot_widget = pg.PlotWidget()
        self.amp_specter_plot_widget.setBackground(None)
        self.ui.PlotLayout.addWidget(self.amp_specter_plot_widget)
        self.amp_specter_plot_widget.hide()

        self.phase_specter_plot_widget = pg.PlotWidget()
        self.phase_specter_plot_widget.setBackground(None)
        self.ui.PlotLayout.addWidget(self.phase_specter_plot_widget)
        self.phase_specter_plot_widget.hide()
        
        #Создал синус и забрал значение частоты из слайдера
        self.dt = 1e-3
        self.time = np.arange(0, 1 + self.dt, self.dt)
        self.freq = self.ui.FreqSlider.value()
        self.sinus = np.sin(self.time * np.pi * self.freq)
        self.sin_curve = None
        
        #Создал график
        self.create_plot()

        self.__create_callbacks()

    def create_plot(self):
        self.sin_curve = self.signal_plot_widget.plot(self.time, self.sinus, pen=pg.mkPen(color='red', width=2))

    def __create_callbacks(self):
        self.ui.FreqSlider.valueChanged.connect(self.update_frequency)
        self.ui.AmpSpecterCB.clicked.connect(self.update_amp_plot)

    def update_amp_plot(self):
        state = self.ui.AmpSpecterCB.isChecked()
        if state:
            self.amp_specter = np.abs(self.specter)
            self.amp_curve = self.amp_specter_plot_widget.plot(self.freq_line, self.amp_specter,)
            self.amp_specter_plot_widget.show()
        else:
            self.amp_specter_plot_widget.hide()

    def update_frequency(self, freq):
        self.freq = self.ui.FreqSlider.value()
        self.ui.FreqValueLabel.setText(str(freq))
        self.sinus = np.sin(2 * self.time * np.pi * self.freq)
        self.specter = np.fft.rfft(self.sinus)
        self.freq_line = np.linspace(0, 1 / (2 * self.dt), len(self.specter))
        self.update_plot()

    def update_plot(self):
        self.sin_curve.setData(self.time, self.sinus)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowIcon(QtGui.QIcon('app.ico'))
    window.show()
    sys.exit(app.exec())