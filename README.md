
# HeII Lab

**Open-source computational research tools for superfluid helium (He II).**

HeII Lab is an exploratory, reproducible software project for developing and testing computational models relevant to superfluid helium.

The project starts with small, independently verifiable numerical experiments. Its first experiment implements a reduced one-dimensional damped-wave model inspired by second-sound propagation.

> **Scientific scope:** Experiment 001 is a mathematical and numerical test case. Its current test parameters are illustrative and are not measured He II properties. Passing software tests does not validate the model against physical experiments.

## Goals

- Make numerical experiments reproducible and easy to run.
- Document equations, assumptions, numerical methods, and limitations.
- Build a foundation for future models and comparisons with published data.
- Keep the project usable without paid infrastructure or hosted CI services.
- Encourage collaboration between software developers, physicists, and researchers.

## Current status

- Experiment 001: 1D damped wave with periodic boundaries.
- Numerical method: explicit centered finite differences.
- Analytical references: continuous and semi-discrete solutions.
- Automated tests: 6 passing tests.
- Container: Docker and Docker Compose.

## Requirements

For local development:

- Python 3.11 recommended.
- Git.
- Docker Engine/Desktop and Docker Compose (optional).

No cloud account or paid service is required.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/heii-lab.git
cd heii-lab
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Run tests

```bash
python -m pytest -v
```

## Run with Docker

Build the image:

```bash
docker compose build
```

Run the tests:

```bash
docker compose run --rm heii-lab
```

## Run the validation script

On macOS/Linux:

```bash
chmod +x scripts/validate.sh
./scripts/validate.sh
```

This runs the tests locally, builds the Docker image, and runs the tests inside Docker.

No GitHub Actions or hosted CI service is required.

## Run Experiment 001

The project exposes the following command:

```bash
heii-experiment-001
```

The implementation is located at:

```text
src/heii_lab/experiments/second_sound_1d.py
```

## Scientific documentation

- [Reduced second-sound-inspired model](docs/theory/second-sound.md)
- [Experiment 001](docs/experiments/experiment-001.md)

## Reproducibility principles

Every experiment should document:

1. Governing equations and assumptions.
2. Units and provenance of physical parameters.
3. Initial and boundary conditions.
4. Numerical method and stability restrictions.
5. Software version and configuration.
6. Validation methodology and limitations.

Physical parameters must not be presented as experimental He II data unless their source, temperature, pressure, and applicable conditions are documented.

## Contributing

Contributions are welcome.

Please include tests and document the scientific motivation, assumptions, and references supporting new physical models.

Contributions are distributed under the project's MIT License. Contributors should only submit material they have the right to license under those terms.

## License

HeII Lab is released under the MIT License.

Copyright (c) 2026 Bruno Denardi.

See [LICENSE](LICENSE) for the complete license text.
