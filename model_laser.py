import numpy as np

class LaserConstans:

    @classmethod
    def setUserDefinedValues(cls, laser_energy, absorption_coef, reflectance,
        pulse_duration, laser_radius, lattice_param, lattice_layer,measure_time):
        cls.laser_energy = laser_energy
        cls.absorption_coef = absorption_coef*1e9
        cls.reflectance = reflectance
        cls.pulse_duration = pulse_duration*10**(-15)
        cls.laser_radius = laser_radius*10**(-6)
        cls.peak_pow = 0.94 * cls.laser_energy/cls.pulse_duration
        cls.lattice_param = lattice_param
        cls.lattice_layer = lattice_layer
        cls.laser_depth = cls.lattice_param * lattice_layer
        cls.measure_time = measure_time*10**(-15)


class Exponents:

    def time_exponent(t, tau):
        return np.exp(-4*np.log(2)*t**2 / tau**2)

    def radius_exponent(r, radius):
        return np.exp(-(r**2)/radius**2)

    def depth_exponent(z, alpha):
        return np.exp(-alpha*z)

class LaserSource:
    def calc_S(t,peak_pow, r, z, tau, radius, alpha, reflectance):
        return (peak_pow * alpha*(1-reflectance)
                *Exponents.time_exponent(t, tau)*Exponents.radius_exponent(r, radius)
                *Exponents.depth_exponent(z, alpha))


def Calculate_Laser():
    R_laser = LaserConstans.laser_radius
    Sigma = R_laser / np.sqrt(2)
    r_max = 2*Sigma
    x = np.linspace(-r_max, r_max, 200)
    y = np.linspace(-r_max, r_max, 200)
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)
    Z = LaserConstans.laser_depth
    t = LaserConstans.measure_time
    S = LaserSource.calc_S(t, LaserConstans.peak_pow, R, Z, LaserConstans.pulse_duration, LaserConstans.laser_radius,
        LaserConstans.absorption_coef, LaserConstans.reflectance)
    return X, Y, S
