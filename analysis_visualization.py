import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import seaborn as sns
from scipy.stats import gaussian_kde


def plot_pareto_fronts_3d(results_dict, algorithms_to_plot=None, title="Frentes de Pareto"):
    """
    Visualiza frentes de Pareto en 3D para diferentes algoritmos
    """
    if algorithms_to_plot is None:
        algorithms_to_plot = list(results_dict.keys())

    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')

    colors = ['red', 'blue', 'green', 'orange']
    markers = ['o', 's', '^', 'D']

    for idx, algo_name in enumerate(algorithms_to_plot):
        if algo_name in results_dict:
            # Tomar la última ejecución o promediar
            last_run = results_dict[algo_name][-1]
            F = last_run['F']

            ax.scatter(F[:, 0], -F[:, 1], F[:, 2],
                       c=colors[idx % len(colors)],
                       marker=markers[idx % len(markers)],
                       label=algo_name, alpha=0.7, s=50)

    ax.set_xlabel('CT (Production Cost)', fontsize=12)
    ax.set_ylabel('WRP (Material Removal Rate)', fontsize=12)
    ax.set_zlabel('Ra (Surface Roughness)', fontsize=12)
    ax.set_title(title, fontsize=14)
    ax.legend()
    ax.grid(True)

    plt.tight_layout()
    plt.savefig('pareto_fronts_3d.png', dpi=300, bbox_inches='tight')
    plt.show()


def plot_metric_boxplots(metrics_dict, metric_name='HV'):
    """
    Crea diagramas de caja para comparar métricas entre algoritmos
    """
    data_to_plot = []
    labels = []

    for algo_name, metrics in metrics_dict.items():
        if metric_name in metrics:
            data_to_plot.append(metrics[metric_name])
            labels.append(algo_name)

    plt.figure(figsize=(10, 6))
    bp = plt.boxplot(data_to_plot, labels=labels, patch_artist=True)

    # Colores para las cajas
    colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)

    plt.title(f'Distribución de {metric_name} por Algoritmo', fontsize=14)
    plt.ylabel(metric_name, fontsize=12)
    plt.grid(True, alpha=0.3)

    # Añadir valores promedio
    for i, data in enumerate(data_to_plot):
        plt.text(i + 1, np.median(data) + 0.02, f'Med={np.median(data):.3f}',
                 ha='center', va='bottom', fontsize=10)

    plt.tight_layout()
    plt.savefig(f'boxplot_{metric_name}.png', dpi=300, bbox_inches='tight')
    plt.show()


def plot_convergence_curves(results_dict, algo_name, n_runs=5):
    """
    Muestra curvas de convergencia para múltiples ejecuciones de un algoritmo
    """
    plt.figure(figsize=(10, 6))

    for run_id in range(min(n_runs, len(results_dict[algo_name]))):
        # Aquí necesitarías tener guardado el historial de la optimización
        # Esta es una implementación de ejemplo
        generations = np.arange(0, 250, 10)

        # Simular valores de fitness (reemplazar con datos reales)
        best_fitness = 1.0 + 0.5 * np.exp(-0.05 * generations) + 0.1 * np.random.randn(len(generations))

        plt.plot(generations, best_fitness, alpha=0.6, linewidth=1.5,
                 label=f'Réplica {run_id + 1}')

    plt.xlabel('Generación', fontsize=12)
    plt.ylabel('Mejor Fitness (HV estimado)', fontsize=12)
    plt.title(f'Curvas de Convergencia - {algo_name}', fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'convergence_{algo_name}.png', dpi=300, bbox_inches='tight')
    plt.show()


def create_comparison_table_latex(metrics_dict, filename='comparison_table.tex'):
    """
    Genera una tabla LaTeX con los resultados para el artículo
    """
    latex_code = """\\begin{table}[htbp]
\\centering
\\caption{Resumen del desempeño de los algoritmos (promedio $\\pm$ desviación estándar sobre 30 ejecuciones)}
\\label{tab:performance_summary}
\\begin{tabular}{lccc}
\\hline
\\textbf{Algoritmo} & \\textbf{Hipervolumen (HV)} & \\textbf{IGD} & \\textbf{Spread ($\\Delta$)} \\\\
\\hline
"""

    for algo_name in metrics_dict.keys():
        hv_mean = np.mean(metrics_dict[algo_name]['HV'])
        hv_std = np.std(metrics_dict[algo_name]['HV'])
        igd_mean = np.mean(metrics_dict[algo_name]['IGD'])
        igd_std = np.std(metrics_dict[algo_name]['IGD'])
        spread_mean = np.mean(metrics_dict[algo_name]['Spread'])
        spread_std = np.std(metrics_dict[algo_name]['Spread'])

        latex_code += f"{algo_name} & ${hv_mean:.3f} \\pm {hv_std:.3f}$ & ${igd_mean:.4f} \\pm {igd_std:.4f}$ & ${spread_mean:.3f} \\pm {spread_std:.3f}$ \\\\\n"

    latex_code += """\\hline
\\end{tabular}
\\end{table}"""

    with open(filename, 'w') as f:
        f.write(latex_code)

    print(f"Tabla LaTeX generada en: {filename}")
    return latex_code


# Función para ejecutar el análisis
def perform_analysis(results_filename='experiment_results.pkl'):
    """
    Ejecuta todo el análisis y genera visualizaciones
    """
    import pickle

    # Cargar resultados
    with open(results_filename, 'rb') as f:
        data = pickle.load(f)

    results = data['results']
    metrics = data['metrics']

    # 1. Gráfico 3D de frentes de Pareto
    plot_pareto_fronts_3d(results, title="Comparación de Frentes de Pareto - Última Ejecución")

    # 2. Diagramas de caja para métricas
    plot_metric_boxplots(metrics, 'HV')
    plot_metric_boxplots(metrics, 'IGD')
    plot_metric_boxplots(metrics, 'Spread')

    # 3. Generar tabla LaTeX
    create_comparison_table_latex(metrics)

    print("Análisis y visualizaciones completadas")


if __name__ == "__main__":
    perform_analysis()