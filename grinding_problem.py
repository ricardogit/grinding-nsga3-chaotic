import numpy as np
from pymoo.core.problem import Problem


class SurfaceGrindingProblem(Problem):
    """
    Problema de optimización multiobjetivo del rectificado superficial
    Basado en el modelo matemático del artículo
    """

    def __init__(self):
        # Límites de las variables (Vs, Vw, Doc)
        xl = np.array([1.0, 10.0, 0.01])  # Límites inferiores
        xu = np.array([2.023, 22.7, 0.14])  # Límites superiores

        # 3 objetivos: Minimizar CT, Maximizar WRP, Minimizar Ra
        super().__init__(n_var=3, n_obj=3, n_constr=0, xl=xl, xu=xu)

        # Parámetros constantes (de la Tabla 1)
        self.params = {
            'Mc': 30.0,  # $/h
            'p': 1.0,  # pc
            'Lw': 300.0,  # mm
            'Le': 25.0,  # mm
            'fb': 2.0,  # mm/pass
            'aw': 0.1,  # mm (roughing)
            'ap': 0.0505,  # mm/pass (roughing)
            'Sp': 2.0,  # pass
            'De': 355.0,  # mm
            'Nt': 12.0,
            'Ntd': 2000.0,
            'Cd': 25.0,  # $
            'Cs': 0.003,  # $/mm3
            'Rc': 58.0,
            'VOL': 6.99,  # %
            'Dg': 0.3,  # mm
            'b_w': 15.0,  # mm (ancho de pieza)
            'b_c': 15.0,  # mm (ancho de contacto)
            'b_s': 20.0,  # mm (ancho de muela)
            't1': 0.5,  # min (tiempo de preparación)
            't_ch': 1.0,  # min (tiempo de cambio)
            'V_r': 10.0,  # m/min (velocidad de rápido)
            'S_d': 100.0,  # mm (distancia de seguro)
            'N_d': 8.0,  # (número de diamantados)
            'L': 0.2  # mm (longitud de contacto)
        }

    def _evaluate(self, X, out, *args, **kwargs):
        """
        Evaluación de las funciones objetivo
        """
        n_samples = X.shape[0]
        F = np.zeros((n_samples, self.n_obj))

        for i in range(n_samples):
            Vs, Vw, Doc = X[i, :]

            # 1. Costo de producción (CT) - MINIMIZAR
            CT = self._calculate_production_cost(Vs, Vw, Doc)

            # 2. Tasa de remoción de material (WRP) - MAXIMIZAR (se convierte a minimizar negativo)
            WRP = self._calculate_production_rate(Vs, Vw, Doc)

            # 3. Rugosidad superficial (Ra) - MINIMIZAR
            Ra = self._calculate_surface_roughness(Vs, Vw, Doc)

            F[i, 0] = CT  # Minimizar
            F[i, 1] = -WRP  # Convertir maximización a minimización
            F[i, 2] = Ra  # Minimizar

        out["F"] = F

    def _calculate_production_cost(self, Vs, Vw, Doc):
        """
        Calcula el costo de producción CT (ecuación 5)
        """
        p = self.params

        # Tiempo de corte
        cutting_time = ((p['Lw'] + p['Le']) / (Vw * 1000)) * \
                       ((p['b_w'] + p['b_c']) / p['fb']) * \
                       (p['aw'] / p['ap'] + p['Sp'] + \
                        (p['aw'] * p['b_w'] * p['Lw']) / \
                        (np.pi * p['De'] * p['b_s'] * p['ap'] * p['Rc']))

        # Tiempo no productivo
        non_prod_time = (p['S_d'] / p['V_r'] + p['t1']) + \
                        p['t_ch'] / p['Nt'] + \
                        (np.pi * p['b_s'] * p['De']) / \
                        (p['N_d'] * p['L'] * Vs * 1000)

        # Costo de la muela
        wheel_cost = p['Cs'] * ((p['aw'] * p['b_w'] * p['Lw']) / (p['p'] * p['Rc']) + \
                                (np.pi * Doc * p['b_c'] * p['De']) / (p['p'] * p['N_d']))

        # Costo de diamantado
        dressing_cost = p['Cd'] / (p['p'] * p['Ntd'])

        CT = (p['Mc'] / 60) * (cutting_time + non_prod_time) + wheel_cost + dressing_cost

        return CT

    def _calculate_production_rate(self, Vs, Vw, Doc):
        """
        Calcula la tasa de remoción WRP (ecuación 6)
        """
        p = self.params

        WRP = 94.4 * ((1 + 2 * Doc / (3 * p['L'])) * \
                      p['L'] ** 0.5789 * \
                      (Vw / Vs) ** 0.1578 * Vs) / \
              (p['De'] ** 0.141 * \
               (p['VOL'] / 100) ** 0.47 * \
               p['Dg'] ** 0.131 * \
               p['Rc'] ** 1.421)

        return WRP

    def _calculate_surface_roughness(self, Vs, Vw, Doc):
        """
        Calcula la rugosidad superficial Ra (ecuaciones 7-9)
        """
        p = self.params

        # Tiempo promedio de corte T_AVE (ecuación 7)
        T_AVE = 12.5e3 * (p['Dg'] ** 0.5925 * p['ap'] ** 0.7037) / \
                p['De'] ** 0.296 * \
                (1 + Doc / p['L']) * \
                p['L'] ** 0.5925 * \
                (Vw / Vs) ** 0.5925

        # Convertir T_AVE a Ra (ecuaciones 8-9)
        if T_AVE <= 0.254:
            Ra = 0.4587 * T_AVE ** 0.30
        else:
            Ra = 0.7866 * T_AVE ** 0.72

        return Ra
    