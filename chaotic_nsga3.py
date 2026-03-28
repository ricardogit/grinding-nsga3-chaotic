import numpy as np
from pymoo.algorithms.moo.nsga3 import NSGA3
from pymoo.core.sampling import Sampling
from pymoo.core.mutation import Mutation
from pymoo.operators.crossover.sbx import SBX


class ChebyshevChaoticSampling(Sampling):
    """
    Inicialización caótica de la población usando mapa de Chebyshev
    """

    def __init__(self, p_order=4, var_type=np.float64):
        super().__init__()
        self.p_order = p_order  # Orden del mapa de Chebyshev
        self.var_type = var_type

    def _do(self, problem, n_samples, **kwargs):
        # Obtener límites del problema
        xl, xu = problem.bounds()
        n_var = problem.n_var

        # Generar semillas únicas para cada variable de cada individuo
        np.random.seed()  # Resetear semilla aleatoria
        seeds = np.random.random((n_samples, n_var)) * 0.1 - 0.05  # Pequeñas perturbaciones

        # Matriz para población inicial
        X = np.zeros((n_samples, n_var))

        # Generar secuencia caótica para cada variable
        for i in range(n_samples):
            for j in range(n_var):
                # Inicializar con semilla
                x = seeds[i, j]

                # Generar secuencia caótica de Chebyshev
                chaotic_sequence = []
                for _ in range(100):  # Transiente inicial
                    x = np.cos(self.p_order * np.arccos(x))

                # Tomar el siguiente valor como inicialización
                for _ in range(10):  # Generar 10 valores, tomar el último
                    x = np.cos(self.p_order * np.arccos(x))
                    chaotic_sequence.append(x)

                # Normalizar de [-1, 1] a [0, 1] y escalar a límites del problema
                chaotic_value = (chaotic_sequence[-1] + 1) / 2  # Normalizar a [0,1]
                X[i, j] = xl[j] + chaotic_value * (xu[j] - xl[j])

        return X


class ChaoticPolynomialMutation(Mutation):
    """
    Mutación polinómica híbrida con perturbación caótica
    """

    def __init__(self, eta=20, prob=1.0, chaos_prob=0.3):
        super().__init__()
        self.eta = eta
        self.prob = prob
        self.chaos_prob = chaos_prob  # Probabilidad de usar mutación caótica
        self.p_order = 4

    def _do(self, problem, X, **kwargs):
        X = X.astype(float)
        Y = np.copy(X)

        xl, xu = problem.bounds()

        for i in range(len(X)):
            if np.random.random() < self.prob:
                for j in range(problem.n_var):
                    if np.random.random() < 0.5:  # Decidir tipo de mutación
                        # Mutación caótica
                        if np.random.random() < self.chaos_prob:
                            # Generar valor caótico
                            x = np.random.random() * 0.2 - 0.1  # Pequeña semilla
                            for _ in range(50):
                                x = np.cos(self.p_order * np.arccos(x))

                            # Perturbación caótica
                            delta_chaos = (x + 1) / 2 - 0.5  # Mapear a [-0.5, 0.5]
                            y = Y[i, j] + delta_chaos * (xu[j] - xl[j])

                        # Mutación polinómica estándar
                        else:
                            y = Y[i, j]
                            delta1 = (y - xl[j]) / (xu[j] - xl[j])
                            delta2 = (xu[j] - y) / (xu[j] - xl[j])

                            mut_pow = 1.0 / (self.eta + 1.0)

                            if np.random.random() <= 0.5:
                                xy = 1.0 - delta1
                                rand_val = np.random.random()
                                val = 2.0 * rand_val + (1.0 - 2.0 * rand_val) * xy ** (self.eta + 1.0)
                                if val < 0:
                                    val = abs(val)  # Ensure val is positive to avoid power calculation errors
                                delta_q = val ** mut_pow - 1.0
                            else:
                                xy = 1.0 - delta2
                                rand_val2 = np.random.random()
                                val = 2.0 * (1.0 - rand_val2) + 2.0 * (rand_val2 - 0.5) * xy ** (self.eta + 1.0)
                                if val < 0:
                                    val = abs(val)  # Ensure val is positive to avoid power calculation errors
                                delta_q = 1.0 - val ** mut_pow

                            y = y + delta_q * (xu[j] - xl[j])

                        # Asegurar límites
                        Y[i, j] = np.clip(y, xl[j], xu[j])

        return Y


class C_NSGA3(NSGA3):
    """
    Algoritmo C-NSGA-III con inicialización y mutación caóticas
    """

    def __init__(self, ref_dirs,
                 pop_size=100,
                 sampling=ChebyshevChaoticSampling(),
                 crossover=SBX(prob=0.9, eta=30, n_offsprings=2),
                 mutation=ChaoticPolynomialMutation(prob=1.0, chaos_prob=0.3),
                 **kwargs):
        # Usar población size basada en ref_dirs si no se especifica
        if pop_size is None:
            pop_size = len(ref_dirs)

        super().__init__(ref_dirs=ref_dirs,
                         pop_size=pop_size,
                         sampling=sampling,
                         crossover=crossover,
                         mutation=mutation,
                         **kwargs)
        