import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import wilcoxon


class ParetoMetrics:
    """
    Clase para calcular métricas de calidad del frente de Pareto
    """

    @staticmethod
    def calculate_hypervolume(pareto_front, ref_point):
        """
        Calcula el Hipervolumen (HV) del frente de Pareto
        """
        if len(pareto_front) == 0:
            return 0.0

        # Ordenar por el primer objetivo
        sorted_front = np.array(sorted(pareto_front, key=lambda x: x[0]))

        # Calcular hipervolumen (versión simplificada para 3 objetivos)
        hv = 0.0
        for i in range(len(sorted_front)):
            if i == 0:
                volume = (ref_point[0] - sorted_front[i, 0]) * \
                         (ref_point[1] - sorted_front[i, 1]) * \
                         (ref_point[2] - sorted_front[i, 2])
            else:
                volume = (sorted_front[i - 1, 0] - sorted_front[i, 0]) * \
                         (ref_point[1] - sorted_front[i, 1]) * \
                         (ref_point[2] - sorted_front[i, 2])
            hv += volume

        return hv

    @staticmethod
    def calculate_igd(pareto_front, true_pareto):
        """
        Calcula la Distancia Generacional Invertida (IGD)
        """
        if len(pareto_front) == 0 or len(true_pareto) == 0:
            return np.inf

        # Calcular distancia mínima de cada punto del verdadero frente al aproximado
        distances = []
        for true_point in true_pareto:
            min_dist = np.min(np.linalg.norm(pareto_front - true_point, axis=1))
            distances.append(min_dist)

        return np.mean(distances)

    @staticmethod
    def calculate_spread(pareto_front, true_pareto):
        """
        Calcula el Spread (Δ) - métrica de diversidad
        """
        if len(pareto_front) < 2:
            return 1.0

        # Distancias entre soluciones consecutivas en el frente
        sorted_front = np.array(sorted(pareto_front, key=lambda x: x[0]))
        d = np.linalg.norm(sorted_front[1:] - sorted_front[:-1], axis=1)
        d_mean = np.mean(d)

        # Distancias a los puntos extremos del frente verdadero
        d_f = []
        for m in range(true_pareto.shape[1]):
            extreme_true = true_pareto[:, m].min() if m == 1 else true_pareto[:, m].max()
            # Encontrar el punto más cercano en el frente aproximado
            idx = np.argmin(np.abs(sorted_front[:, m] - extreme_true))
            if idx == 0 or idx == len(sorted_front) - 1:
                d_f.append(np.linalg.norm(sorted_front[idx] - extreme_true))

        d_f = np.array(d_f)

        # Calcular Spread
        if len(d) > 0 and d_mean > 0:
            spread = (np.sum(np.abs(d - d_mean)) + np.sum(d_f)) / \
                     (len(d) * d_mean + np.sum(d_f))
        else:
            spread = 1.0

        return spread

    @staticmethod
    def normalize_front(front, ideal_point, nadir_point):
        """
        Normaliza el frente de Pareto entre 0 y 1
        """
        return (front - ideal_point) / (nadir_point - ideal_point + 1e-10)


class StatisticalAnalysis:
    """
    Clase para análisis estadístico de resultados
    """

    @staticmethod
    def wilcoxon_test_multiple_metrics(c_nsga3_metrics, other_algorithm_metrics, alpha=0.05):
        """
        Prueba de Wilcoxon para comparar múltiples métricas a la vez
        """
        results = {}
        
        for metric in c_nsga3_metrics.keys():
            if metric in other_algorithm_metrics:
                # Convertir a arrays numpy y filtrar valores no NaN
                arr1 = np.array(c_nsga3_metrics[metric])
                arr2 = np.array(other_algorithm_metrics[metric])
                
                # Eliminar NaN values
                mask = ~(np.isnan(arr1) | np.isnan(arr2))
                filtered_arr1 = arr1[mask]
                filtered_arr2 = arr2[mask]
                
                # Si no hay suficientes datos para la prueba, retornar valores por defecto
                if len(filtered_arr1) < 3 or len(filtered_arr2) < 3:
                    results[metric] = {
                        'statistic': np.nan,
                        'p_value': np.nan,
                        'significant': False,
                        'alpha': alpha
                    }
                    continue
                
                try:
                    # Realizar prueba de Wilcoxon para muestras pareadas
                    stat, p_value = wilcoxon(filtered_arr1, filtered_arr2)
                    
                    # Determinar significancia
                    significant = p_value < alpha
                    
                except ValueError:
                    # Si no hay diferencias únicas o hay problemas con la distribución
                    results[metric] = {
                        'statistic': np.nan,
                        'p_value': np.nan,
                        'significant': False,
                        'alpha': alpha
                    }
                    continue

                results[metric] = {
                    'statistic': stat,
                    'p_value': p_value,
                    'significant': significant,
                    'alpha': alpha
                }
        
        return results

    @staticmethod
    def summarize_metrics(metrics_dict):
        """
        Genera resumen estadístico de métricas
        """
        summary = {}
        for algo_name, metrics in metrics_dict.items():
            summary[algo_name] = {
                'mean': {k: np.mean(v) for k, v in metrics.items()},
                'std': {k: np.std(v) for k, v in metrics.items()},
                'median': {k: np.median(v) for k, v in metrics.items()},
                'min': {k: np.min(v) for k, v in metrics.items()},
                'max': {k: np.max(v) for k, v in metrics.items()}
            }
        return summary

    @staticmethod
    def topsis_decision(matrix, weights, criteria_types):
        """
        Método TOPSIS para la selección de parámetros óptimos
        matrix: matriz de desempeño (filas: alternativas, columnas: criterios)
        weights: pesos de los criterios
        criteria_types: booleanos indicando si cada criterio es beneficio (True) o costo (False)
        """
        # Convertir a array si es necesario
        matrix = np.array(matrix)
        
        # Evitar división por cero en la normalización
        column_norms = np.sqrt(np.sum(matrix ** 2, axis=0))
        # Evitar división por cero
        column_norms = np.where(column_norms == 0, 1, column_norms)
        
        # Normalizar la matriz
        normalized_matrix = matrix / column_norms
        
        # Multiplicar por pesos
        weighted_matrix = normalized_matrix * weights
        
        # Solución ideal positiva y negativa
        ideal_best = np.array([
            weighted_matrix[:, j].max() if criteria_types[j] else weighted_matrix[:, j].min()
            for j in range(weighted_matrix.shape[1])
        ])
        ideal_worst = np.array([
            weighted_matrix[:, j].min() if criteria_types[j] else weighted_matrix[:, j].max()
            for j in range(weighted_matrix.shape[1])
        ])
        
        # Distancias a las soluciones ideales
        dist_best = np.sqrt(np.sum((weighted_matrix - ideal_best) ** 2, axis=1))
        dist_worst = np.sqrt(np.sum((weighted_matrix - ideal_worst) ** 2, axis=1))
        
        # Puntuaciones de proximidad relativa
        denominator = dist_best + dist_worst
        # Evitar división por cero si dist_best y dist_worst son ambas 0
        denominator = np.where(denominator == 0, 1, denominator)
        scores = dist_worst / denominator
        
        return scores
