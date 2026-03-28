# A Chaotic Map-Enhanced NSGA-III Algorithm for Robust Multi-Objective Optimization in Surface Grinding Processes

[![DOI](https://zenodo.org/badge/DOI/YOUR_ZENODO_DOI.svg)](https://doi.org/YOUR_ZENODO_DOI)

## Description

This repository contains the source code and datasets associated with the research paper submitted to The International Journal of Advanced Manufacturing Technology (Springer).

The implementation presents a Chaotic Map-Enhanced NSGA-III algorithm designed for robust multi-objective optimization in surface grinding processes. The algorithm improves convergence and diversity in the Pareto front by integrating chaotic maps into the evolutionary optimization process.

## Authors

| Author | Affiliation | Country |
|--------|-------------|---------|
| **Ricardo Lorenzo Avila Rondon** | Universidad Autónoma de Coahuila | México |
| **Alexis Cordoves Garcia** | Universidad UTE | Ecuador |

## Repository Contents

| File | Description |
|------|-------------|
| `grinding_problem.py` | Mathematical model of the surface grinding optimization problem |
| `chaotic_nsga3.py` | Implementation of the chaotic map-enhanced NSGA-III algorithm |
| `experiment_runner.py` | Scripts for running computational experiments |
| `metrics_utils.py` | Performance metrics calculation (IGD, HV, Spread, etc.) |
| `analysis_visualization.py` | Visualization and analysis tools for results |
| `run_experiment.py` | Main entry point for executing experiments |
| `experiment_results.pkl` | Experimental results data |

## Requirements

- Python 3.8 or higher
- Required packages: `numpy`, `scipy`, `matplotlib`, `pandas`

## Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/grinding-nsga3-chaotic.git
cd grinding-nsga3-chaotic

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Running the Optimization

```bash
python run_experiment.py
```

### Key Parameters

You can modify the following parameters in the configuration:

- `population_size`: Number of individuals in the population (default: 100)
- `max_generations`: Maximum number of generations (default: 500)
- `chaotic_map_type`: Type of chaotic map (e.g., 'logistic', 'tent', 'sinusoidal')
- `num_objectives`: Number of objectives for the grinding problem

### Example

```python
from chaotic_nsga3 import ChaoticNSGA3
from grinding_problem import SurfaceGrindingProblem

# Initialize the problem
problem = SurfaceGrindingProblem()

# Initialize the algorithm
algorithm = ChaoticNSGA3(
    population_size=100,
    max_generations=500,
    chaotic_map_type='logistic'
)

# Run optimization
results = algorithm.optimize(problem)
```

## Reproducing Results

To reproduce the experiments reported in the manuscript:

```bash
python experiment_runner.py --config default
```

## Performance Metrics

The following metrics are implemented for algorithm evaluation:

- **Inverted Generational Distance (IGD)**
- **Hypervolume (HV)**
- **Spread (Δ)**
- **Epsilon Indicator (ε)**

## Data and Materials

All data and code necessary to reproduce the results of this study are available in this repository under the MIT License.

## License

This work is licensed under the [MIT License](LICENSE).

## Citation

If you use this code in your research, please cite the following paper:

```bibtex
@article{cordoves2026chaotic,
  title={A Chaotic Map-Enhanced NSGA-III Algorithm for Robust Multi-Objective Optimization in Surface Grinding Processes},
  author={Cordoves Garcia, Alexis and Lorenzo Avila Rondon, Ricardo},
  journal={The International Journal of Advanced Manufacturing Technology},
  publisher={Springer},
  year={2026},
  doi={PAPER_DOI_HERE}
}
```

## Contact

**Corresponding Author:** Dr. Alexis Cordoves Garcia  
**Affiliation:** Universidad UTE, Ecuador  
**Email:** alexis.cordoves@ute.edu.ec

**Co-Author:** Dr. Ricardo Lorenzo Avila Rondon  
**Affiliation:** Universidad Autónoma de Coahuila, México

## Acknowledgments

This research was supported by [FUNDING_AGENCY_NAME] under Grant [NUMBER].

---

**Associated Manuscript:** Submitted to The International Journal of Advanced Manufacturing Technology (Springer)  
**Manuscript ID:** JAMT-D-26-01476
