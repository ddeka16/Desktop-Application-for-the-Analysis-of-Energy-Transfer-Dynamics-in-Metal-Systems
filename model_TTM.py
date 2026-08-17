import numpy as np
from model_laser import LaserSource

class TTMConstans:

    @classmethod
    def setUserDefinedValues(cls, gel, ges, gsl, clConst, cConst, gamma, pulse_duration,
        laser_energy, laser_radius, depth, absorption_coef, reflectance, n, h, measure_time):
           cls.Gel_coef = gel
           cls.Ges_coef = ges
           cls.Gsl_coef = gsl
           cls.Cl_const_coef = clConst
           cls.C_const_coef = cConst
           cls.gamma_coef = gamma
           cls.pulse_duration = pulse_duration
           cls.laser_energy = laser_energy
           cls.laser_pow =  0.94 * cls.laser_energy / cls.pulse_duration
           cls.laser_radius = laser_radius
           cls.depth = depth
           cls.absorption_coef = absorption_coef
           cls.reflectance_coef = reflectance
           cls.n = n
           cls.h = h
           cls.measure_time = measure_time

class Heat_Capacity:

    def Ce(Te):
        return TTMConstans.gamma_coef * Te

    def Cs(Te):
        return TTMConstans.C_const_coef - TTMConstans.Cl_const_coef - Heat_Capacity.Ce(Te)


class ThreeTemperaturesModel:

    def ElectronEq(x, r, Te, Ts, Tl):
        return (-(TTMConstans.Gel_coef * (Te - Tl) / (Heat_Capacity.Ce(Te)))
           - ((TTMConstans.Ges_coef * (Te - Ts)) / (Heat_Capacity.Ce(Te)))
           + ((LaserSource.calc_S(x, TTMConstans.laser_pow, r, TTMConstans.depth, TTMConstans.pulse_duration,
           TTMConstans.laser_radius, TTMConstans.absorption_coef, TTMConstans.reflectance) / Heat_Capacity.Ce(Te))))

    def SpinEq(x, Te, Ts, Tl):
        return (-(TTMConstans.Ges_coef * (Ts-Te)) / -(Heat_Capacity.Cs(Te))
           - (TTMConstans.Gsl_coef * (Ts - Tl)) / -(Heat_Capacity.Cs(Te)))

    def LatticeEq(x, Te, Ts, Tl):

        return (-((TTMConstans.Gel_coef * (Tl- Te)) / (TTMConstans.Cl_const_coef))
           - (TTMConstans.Gsl_coef * (Tl - Ts)) / (TTMConstans.Cl_const_coef))

    def calcRK4(ElectronEq, SpinEq, LatticeEq, X, R, Y1, Y2, Y3, n, h):

       hh = 0.5 * h
       Nr = len(R)
       for i in range(n):
           X[i+1] = X[i] + h
           for j in range (Nr):
                k1 = h * ElectronEq(X[i], R[j], Y1[i,j], Y2[i,j], Y3[i,j])
                m1 = h * SpinEq(X[i], Y1[i,j], Y2[i,j], Y3[i,j])
                o1 = h * LatticeEq(X[i], Y1[i,j], Y2[i,j], Y3[i,j])
                k2 = h * ElectronEq(X[i] + hh, R[j], Y1[i,j] + 0.5 * k1, Y2[i,j] + 0.5 * m1, Y3[i,j] + 0.5 * o1)
                m2 = h * SpinEq(X[i] + hh, Y1[i,j] + 0.5 * k1, Y2[i,j] + 0.5 * m1, Y3[i,j] + 0.5 * o1)
                o2 = h * LatticeEq(X[i] + hh, Y1[i,j]+ 0.5 * k1, Y2[i,j] + 0.5 * m1, Y3[i,j] + 0.5 * o1)
                k3 = h * ElectronEq(X[i] + hh, R[j], Y1[i,j] + 0.5 * k2, Y2[i,j] + 0.5 * m2, Y3[i,j] + 0.5 * o2)
                m3 = h * SpinEq(X[i] + hh, Y1[i,j] + 0.5 * k2, Y2[i,j] + 0.5 * m2, Y3[i,j] + 0.5 * o2)
                o3 = h * LatticeEq(X[i] + hh, Y1[i,j] + 0.5 * k2, Y2[i,j] + 0.5 * m2, Y3[i,j] + 0.5 * o2)
                k4 = h * ElectronEq(X[i] + h, R[j], Y1[i,j] + k3, Y2[i,j] + m3, Y3[i,j] + o3)
                m4 = h * SpinEq(X[i] + h, Y1[i,j] + k3, Y2[i,j] + m3, Y3[i,j] + o3)
                o4 = h * LatticeEq(X[i] + h, Y1[i,j] + k3, Y2[i,j] + m3, Y3[i,j] + o3)            
                Y1[i+1,j] = Y1[i,j] + 0.166 * (k1 + (2.0 * k2) + (2.0 * k3) + k4)
                Y2[i+1,j] = Y2[i,j] + 0.166 * (m1 + (2.0 * m2) + (2.0 * m3) + m4)
                Y3[i+1,j] = Y3[i,j] + 0.166 * (o1 + (2.0 * o2) + (2.0 * o3) + o4)


def Calculate_TTM(n, h, Nr, r_max):
    X = np.zeros(n + 1)
    R = np.linspace(0, r_max, Nr)
    Y1 = np.zeros((n + 1, Nr))
    Y2 = np.zeros((n + 1, Nr))
    Y3 = np.zeros((n + 1, Nr))
    Y1[0,:] = 299.99
    Y2[0,:] = 299.99
    Y3[0,:] = 299.99

    ThreeTemperaturesModel.calcRK4(
        ThreeTemperaturesModel.ElectronEq,
        ThreeTemperaturesModel.SpinEq,
        ThreeTemperaturesModel.LatticeEq,
        X, R, Y1, Y2, Y3, n, h
    )
    return X, R, Y1, Y2, Y3






