import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QMessageBox)
import numpy as np
from ui_Window1 import Ui_Window1
from ui_window_choice import Ui_MainWindow
from ui_Window2 import Ui_Window2
from model_TTM import TTMConstans, Calculate_TTM
from model_laser import LaserConstans, Calculate_Laser
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class WindowChoice(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Wybór pomiaru")
        self.ui.open_window1_button.clicked.connect(self.open_window1)
        self.ui.open_window2_button.clicked.connect(self.open_window2)

    def open_window1(self):
        self.w1 = Window1()
        self.w1.show()
        self.close()

    def open_window2(self):
        self.w2 = Window2()
        self.w2.show()
        self.close()

class ParentWindow(QMainWindow):
    def __init__(self):
        super().__init__()

    def back(self):
        self.window_choice = WindowChoice()
        self.window_choice.show()
        self.close()

    def show_error(self, message):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle("Błąd")
        msg.setText(message)
        msg.exec()

class Window1(ParentWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Window1()
        self.ui.setupUi(self)
        self.current_material = "nickel"
        self.setWindowTitle("Pomiar temperatury podukładów")
        self.ui.simulate_button.clicked.connect(self.start_simulation)
        self.ui.set_nickel_button.clicked.connect(self.set_nickel)
        self.ui.set_cobalt_button.clicked.connect(self.set_cobalt)
        self.ui.set_gadolin_button.clicked.connect(self.set_gadolin)
        self.ui.reset_button.clicked.connect(self.reset)
        self.ui.back_button.clicked.connect(self.back)
        self.figure = Figure(figsize=(10,6))
        self.canvas = FigureCanvas(self.figure)
        self.plot_layout = QVBoxLayout(self.ui.graph)
        self.plot_layout.addWidget(self.canvas)
        self.figure2 = Figure(figsize=(10,6))
        self.canvas2 = FigureCanvas(self.figure2)
        self.plot_layout2 = QVBoxLayout(self.ui.widget_e)
        self.plot_layout2.addWidget(self.canvas2)
        self.figure3 = Figure(figsize=(10,6))
        self.canvas3 = FigureCanvas(self.figure3)
        self.plot_layout3 = QVBoxLayout(self.ui.widget_s)
        self.plot_layout3.addWidget(self.canvas3)
        self.figure4 = Figure(figsize=(10,6))
        self.canvas4 = FigureCanvas(self.figure4)
        self.plot_layout4 = QVBoxLayout(self.ui.widget_l)
        self.plot_layout4.addWidget(self.canvas4)

    def set_nickel(self):

        self.current_material = "nickel"
        TTMConstans.Gel_coef = 8.0 * 10**17
        TTMConstans.Ges_coef = 6.0 * 10**17
        TTMConstans.Gsl_coef = 0.3 * 10**17
        TTMConstans.Cl_const_coef = 2.2 * 10**6
        TTMConstans.C_const_coef = 4.0 * 10**6
        TTMConstans.gamma_coef = 6.0 * 10**3
        TTMConstans.pulse_duration_coef = 60*10**(-15)
        TTMConstans.laser_energy_coef = 70
        TTMConstans.laser_radius = 15*10**(-6)
        TTMConstans.depth = 1*10**(-9)
        TTMConstans.absorption_coef = 0.082*1e9
        TTMConstans.reflectance = 0.665
        TTMConstans.n = 1000
        TTMConstans.h = 0.00000000000001
        TTMConstans.measure_time = 50

        self.ui.gel_input.setText(str(TTMConstans.Gel_coef))
        self.ui.ges_input.setText(str(TTMConstans.Ges_coef))
        self.ui.gsl_input.setText(str(TTMConstans.Gsl_coef))
        self.ui.cl_const_input.setText(str(TTMConstans.Cl_const_coef))
        self.ui.c_const_input.setText(str(TTMConstans.C_const_coef))
        self.ui.gamma_input.setText(str(TTMConstans.gamma_coef))
        self.ui.pulse_duration_input.setText(str(TTMConstans.pulse_duration_coef))
        self.ui.laser_energy_input.setText(str(TTMConstans.laser_energy_coef))
        self.ui.radius_input.setText(str(TTMConstans.laser_radius))
        self.ui.depth_input.setText(str(TTMConstans.depth))
        self.ui.n_input.setText(str(TTMConstans.n))
        self.ui.h_input.setText(str(TTMConstans.h))
        self.ui.measure_time_input.setText(str(TTMConstans.measure_time))

    def set_cobalt(self):

        self.current_material = "cobalt"
        TTMConstans.Gel_coef = 7.5 * 10**17
        TTMConstans.Ges_coef = 6.5 * 10**17
        TTMConstans.Gsl_coef = 0.5 * 10**17
        TTMConstans.Cl_const_coef = 2.07 * 10**6
        TTMConstans.C_const_coef = 3.5 * 10**6
        TTMConstans.gamma_coef = 4.9 * 10**3
        TTMConstans.pulse_duration_coef = 60*10**(-15)
        TTMConstans.laser_energy_coef = 70
        TTMConstans.laser_radius = 15*10**(-6)
        TTMConstans.depth = 1*10**(-9)
        TTMConstans.absorption_coef = 0.085*1e9
        TTMConstans.reflectance = 0.667
        TTMConstans.n = 1000
        TTMConstans.h = 0.00000000000001
        TTMConstans.measure_time = 50
        self.ui.gel_input.setText(str(TTMConstans.Gel_coef))
        self.ui.ges_input.setText(str(TTMConstans.Ges_coef))
        self.ui.gsl_input.setText(str(TTMConstans.Gsl_coef))
        self.ui.cl_const_input.setText(str(TTMConstans.Cl_const_coef))
        self.ui.c_const_input.setText(str(TTMConstans.C_const_coef))
        self.ui.gamma_input.setText(str(TTMConstans.gamma_coef))
        self.ui.pulse_duration_input.setText(str(TTMConstans.pulse_duration_coef))
        self.ui.laser_energy_input.setText(str(TTMConstans.laser_energy_coef))
        self.ui.radius_input.setText(str(TTMConstans.laser_radius))
        self.ui.depth_input.setText(str(TTMConstans.depth))
        self.ui.n_input.setText(str(TTMConstans.n))
        self.ui.h_input.setText(str(TTMConstans.h))
        self.ui.measure_time_input.setText(str(TTMConstans.measure_time))

    def set_gadolin(self):

        self.current_material = "gadolin"
        TTMConstans.Gel_coef = 0.45 * 10**17
        TTMConstans.Ges_coef = 0.35 * 10**17
        TTMConstans.Gsl_coef = 0.01 * 10**17
        TTMConstans.Cl_const_coef = 1.78 * 10**6
        TTMConstans.C_const_coef = 1.9 * 10**6
        TTMConstans.gamma_coef = 7.0 * 10**3
        TTMConstans.pulse_duration_coef = 60*10**(-15)
        TTMConstans.laser_energy_coef = 70
        TTMConstans.laser_radius = 15*10**(-6)
        TTMConstans.depth = 1*10**(-9)
        TTMConstans.absorption_coef = 0.024*1e9
        TTMConstans.reflectance = 0.38
        TTMConstans.n = 30000
        TTMConstans.h = 0.00000000000001
        TTMConstans.measure_time = 50
        self.ui.gel_input.setText(str(TTMConstans.Gel_coef))
        self.ui.ges_input.setText(str(TTMConstans.Ges_coef))
        self.ui.gsl_input.setText(str(TTMConstans.Gsl_coef))
        self.ui.cl_const_input.setText(str(TTMConstans.Cl_const_coef))
        self.ui.c_const_input.setText(str(TTMConstans.C_const_coef))
        self.ui.gamma_input.setText(str(TTMConstans.gamma_coef))
        self.ui.pulse_duration_input.setText(str(TTMConstans.pulse_duration_coef))
        self.ui.laser_energy_input.setText(str(TTMConstans.laser_energy_coef))
        self.ui.radius_input.setText(str(TTMConstans.laser_radius))
        self.ui.depth_input.setText(str(TTMConstans.depth))
        self.ui.n_input.setText(str(TTMConstans.n))
        self.ui.h_input.setText(str(TTMConstans.h))
        self.ui.measure_time_input.setText(str(TTMConstans.measure_time))

    def reset(self):
        TTMConstans.Gel_coef = ""
        TTMConstans.Ges_coef = ""
        TTMConstans.Gsl_coef = ""
        TTMConstans.Cl_const_coef = ""
        TTMConstans.C_const_coef = ""
        TTMConstans.gamma_coef = ""
        TTMConstans.pulse_duration_coef = ""
        TTMConstans.laser_energy_coef = ""
        TTMConstans.laser_radius = ""
        TTMConstans.depth = ""
        TTMConstans.absorption_coef = ""
        TTMConstans.reflectance = ""
        TTMConstans.n = ""
        TTMConstans.h = ""
        TTMConstans.measure_time = ""
        self.ui.gel_input.setText(str(TTMConstans.Gel_coef))
        self.ui.ges_input.setText(str(TTMConstans.Ges_coef))
        self.ui.gsl_input.setText(str(TTMConstans.Gsl_coef))
        self.ui.cl_const_input.setText(str(TTMConstans.Cl_const_coef))
        self.ui.c_const_input.setText(str(TTMConstans.C_const_coef))
        self.ui.gamma_input.setText(str(TTMConstans.gamma_coef))
        self.ui.pulse_duration_input.setText(str(TTMConstans.pulse_duration_coef))
        self.ui.laser_energy_input.setText(str(TTMConstans.laser_energy_coef))
        self.ui.radius_input.setText(str(TTMConstans.laser_radius))
        self.ui.depth_input.setText(str(TTMConstans.depth))
        self.ui.n_input.setText(str(TTMConstans.n))
        self.ui.h_input.setText(str(TTMConstans.h))
        self.ui.measure_time_input.setText(str(TTMConstans.measure_time))

    def start_simulation(self):

        try:
            gel = float(self.ui.gel_input.text())
            ges = float(self.ui.ges_input.text())
            gsl = float(self.ui.gsl_input.text())
            cl_const = float(self.ui.cl_const_input.text())
            c_const = float(self.ui.c_const_input.text())
            gamma = float(self.ui.gamma_input.text())
            pulse_duration = float(self.ui.pulse_duration_input.text())
            laser_energy = float(self.ui.laser_energy_input.text())
            laser_radius = float(self.ui.radius_input.text())
            depth = float(self.ui.depth_input.text())
            n = int(self.ui.n_input.text())
            h = float(self.ui.h_input.text())
            measure_time = int(self.ui.measure_time_input.text())
        except ValueError:
            self.show_error("Wprowadzono nieprawidłowe dane")
            self.figure.clf()
            self.figure2.clf()
            self.figure3.clf()
            self.figure4.clf()
            self.canvas.draw()
            self.canvas2.draw()
            self.canvas3.draw()
            self.canvas4.draw()
            return

        TTMConstans.setUserDefinedValues(gel, ges, gsl, cl_const, c_const, gamma, pulse_duration, laser_energy, laser_radius, depth, TTMConstans.absorption_coef,TTMConstans.reflectance, n, h, measure_time)

        X, R, Y1, Y2, Y3 = Calculate_TTM(n, h, 50,laser_radius)

        self.figure.clf()
        ax = self.figure.add_subplot(111)
        j = 0
        ax.plot(X, Y1[:,j], label = "Te")
        ax.plot(X, Y2[:,j], label="Ts")
        ax.plot(X, Y3[:,j], label="Tl")
        ax.set_xlabel("Czas[s]")
        ax.set_ylabel("Temperatura[K]")
        ax.set_title("Temperatury w czasie")
        ax.legend()
        ax.grid()
        self.canvas.draw()

        self.figure2.clf()
        ax2 = self.figure2.add_subplot(111, projection="3d")
        Nr = len(R)
        r_max = R[-1]
        t = measure_time
        x = np.linspace(-r_max, r_max, Nr)
        y = np.linspace(-r_max, r_max, Nr)
        x_grid, y_grid = np.meshgrid(x, y)
        r_grid = np.sqrt(x_grid**2 + y_grid**2)
        t_r = Y1[t,:]
        Z = np.interp(r_grid.flatten(), R, t_r)
        Z = Z.reshape(r_grid.shape)
        ax2.plot_surface(x_grid*1e5, y_grid*1e5 , Z, cmap="inferno")
        ax2.set_xlabel("x [µm]")
        ax2.set_ylabel("y [µm]")
        ax2.set_zlabel(r"T[K]")
        ax2.set_title("Temperatura elektronów")
        self.canvas2.draw()

        self.figure3.clf()
        ax3 = self.figure3.add_subplot(111, projection="3d")
        t_r = Y2[t,:]
        Z = np.interp(r_grid.flatten(), R, t_r)
        Z = Z.reshape(r_grid.shape)
        ax3.plot_surface(x_grid*1e5, y_grid*1e5 , Z, cmap="inferno")
        ax3.set_xlabel("x [µm]")
        ax3.set_ylabel("y [µm]")
        ax3.set_zlabel(r"T[K]")
        ax3.set_title("Temperatura spinów")
        self.canvas3.draw()

        self.figure4.clf()
        ax4 = self.figure4.add_subplot(111, projection="3d")
        t_r = Y3[t,:]
        Z = np.interp(r_grid.flatten(), R, t_r)
        Z = Z.reshape(r_grid.shape)
        ax4.plot_surface(x_grid*1e5, y_grid*1e5 , Z, cmap="inferno")
        ax4.set_xlabel("x [µm]")
        ax4.set_ylabel("y [µm]")
        ax4.set_zlabel(r"T[K]")
        ax4.set_title("Temperatura sieci")
        self.canvas4.draw()

        # self.figure.clf()
        # ax = self.figure.add_subplot(111)
        # ax.plot(X, Y1, label="Temperatura elektronów")
        # ax.plot(X, Y2, label="Temperatura spinów")
        # ax.plot(X, Y3, label="Temperatura sieci")
        # ax.set_xlabel("Czas")
        # ax.set_ylabel("Temperatura (K)")
        # ax.set_title("Zmiana temperatury w czasie")
        # ax.legend()
        # ax.grid()
        # if self.current_material == "gadolin":
        #     ax.set_xlim(-1e-11, 30e-11)
        # self.canvas.draw()


class Window2(ParentWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Window2()
        self.ui.setupUi(self)
        self.setWindowTitle("Pomiar rozkładu natężenia lasera")
        self.ui.back_button.clicked.connect(self.back)
        self.ui.set_nickel_button.clicked.connect(self.set_nickel)
        self.ui.set_cobalt_button.clicked.connect(self.set_cobalt)
        self.ui.set_gadolin_button.clicked.connect(self.set_gadolin)
        self.ui.reset_button.clicked.connect(self.reset)
        self.ui.simulate_button.clicked.connect(self.start_simulation)
        self.figure = Figure(figsize=(10,6))
        self.canvas = FigureCanvas(self.figure)
        self.plot_layout = QVBoxLayout(self.ui.graph)
        self.plot_layout.addWidget(self.canvas)
        self.figure2 = Figure(figsize=(10,6))
        self.canvas2 = FigureCanvas(self.figure2)
        self.plot_layout2 = QVBoxLayout(self.ui.graph2)
        self.plot_layout2.addWidget(self.canvas2)
        self.set_current_material = "nickel"

    def set_nickel(self):
        self.set_current_material = "nickel"
        LaserConstans.pulse_duration = 60
        LaserConstans.absorption_coef = 0.082
        LaserConstans.reflectance = 0.665
        LaserConstans.laser_radius = 15
        LaserConstans.lattice_layer = 0
        LaserConstans.lattice_param = 0.352*10**(-9)
        LaserConstans.laser_energy = 70
        LaserConstans.measure_time = 0
        self.ui.pulse_duration_input.setText(str(LaserConstans.pulse_duration))
        self.ui.absorption_coef_input.setText(str(LaserConstans.absorption_coef))
        self.ui.reflectance_input.setText(str(LaserConstans.reflectance))
        self.ui.laser_radius_input.setText(str(LaserConstans.laser_radius))
        self.ui.lattice_layer_input.setText(str(LaserConstans.lattice_layer))
        self.ui.laser_energy_input.setText(str(LaserConstans.laser_energy))
        self.ui.measure_time_input.setText(str(LaserConstans.measure_time))

    def set_cobalt(self):
        self.set_current_material = "cobalt"
        LaserConstans.pulse_duration = 60
        LaserConstans.absorption_coef = 0.085
        LaserConstans.reflectance = 0.667
        LaserConstans.laser_radius = 15
        LaserConstans.lattice_layer = 0
        LaserConstans.lattice_param = 0.354*10**(-9)
        LaserConstans.laser_energy = 70
        LaserConstans.measure_time = 0
        self.ui.pulse_duration_input.setText(str(LaserConstans.pulse_duration))
        self.ui.absorption_coef_input.setText(str(LaserConstans.absorption_coef))
        self.ui.reflectance_input.setText(str(LaserConstans.reflectance))
        self.ui.laser_radius_input.setText(str(LaserConstans.laser_radius))
        self.ui.lattice_layer_input.setText(str(LaserConstans.lattice_layer))
        self.ui.laser_energy_input.setText(str(LaserConstans.laser_energy))
        self.ui.measure_time_input.setText(str(LaserConstans.measure_time))

    def set_gadolin(self):
        self.set_current_material = "gadolin"
        LaserConstans.pulse_duration = 60
        LaserConstans.absorption_coef = 0.024
        LaserConstans.reflectance = 0.38
        LaserConstans.laser_radius = 15
        LaserConstans.lattice_layer = 0
        LaserConstans.lattice_param = 0.364*10**(-9)
        LaserConstans.laser_energy = 70
        LaserConstans.measure_time = 0
        self.ui.pulse_duration_input.setText(str(LaserConstans.pulse_duration))
        self.ui.absorption_coef_input.setText(str(LaserConstans.absorption_coef))
        self.ui.reflectance_input.setText(str(LaserConstans.reflectance))
        self.ui.laser_radius_input.setText(str(LaserConstans.laser_radius))
        self.ui.lattice_layer_input.setText(str(LaserConstans.lattice_layer))
        self.ui.laser_energy_input.setText(str(LaserConstans.laser_energy))
        self.ui.measure_time_input.setText(str(LaserConstans.measure_time))

    def reset(self):
        LaserConstans.pulse_duration = ""
        LaserConstans.absorption_coef = ""
        LaserConstans.reflectance = ""
        LaserConstans.laser_radius = ""
        LaserConstans.laser_depth = ""
        LaserConstans.laser_energy = ""
        LaserConstans.measure_time = ""
        self.ui.pulse_duration_input.setText(str(LaserConstans.pulse_duration))
        self.ui.absorption_coef_input.setText(str(LaserConstans.absorption_coef))
        self.ui.reflectance_input.setText(str(LaserConstans.reflectance))
        self.ui.laser_radius_input.setText(str(LaserConstans.laser_radius))
        self.ui.lattice_layer_input.setText(str(LaserConstans.laser_depth))
        self.ui.laser_energy_input.setText(str(LaserConstans.laser_energy))
        self.ui.measure_time_input.setText(str(LaserConstans.measure_time))

    def start_simulation(self):
        try:
            pulse_duration = float(self.ui.pulse_duration_input.text())
            absorption_coef = float(self.ui.absorption_coef_input.text())
            reflectance = float(self.ui.reflectance_input.text())
            laser_radius = float(self.ui.laser_radius_input.text())
            lattice_layer = float(self.ui.lattice_layer_input.text())
            laser_energy = float(self.ui.laser_energy_input.text())
            measure_time = float(self.ui.measure_time_input.text())
            lattice_param = LaserConstans.lattice_param
        except ValueError:
            self.show_error("Wprowadzono nieprawidłowe dane")
            self.figure.clf()
            self.figure2.clf()
            self.canvas.draw()
            self.canvas2.draw()
            return

        LaserConstans.setUserDefinedValues(laser_energy, absorption_coef, reflectance, pulse_duration, laser_radius, lattice_param, lattice_layer, measure_time)
        X, Y, S = Calculate_Laser()

        self.figure.clf()
        ax = self.figure.add_subplot(111, projection="3d")
        ax.plot_surface(X*1e6, Y*1e6, S, cmap="inferno")
        ax.set_xlabel("x [µm]")
        ax.set_ylabel("y [µm]")
        ax.set_zlabel(r"S [W/$m^3$]")
        ax.set_title("Rozkład natężenia lasera")
        self.canvas.draw()

        self.figure2.clear()
        ax2 = self.figure2.add_subplot(111)
        contour = ax2.contourf(X*1e6, Y*1e6, S, 50, vmin = 0, vmax = 3e22)
        ax2.set_xlabel("x [µm]")
        ax2.set_ylabel("y [µm]")
        ax2.set_title(f"Przekrój rozkładu natężenia lasera: warstwa {int(round(lattice_layer))} (z = {LaserConstans.laser_depth*1e9:.3f})")
        self.figure2.colorbar(contour, ax=ax2)
        self.canvas2.draw()
        print(np.max(S))
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WindowChoice()
    window.show()
    sys.exit(app.exec())
