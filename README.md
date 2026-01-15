# Hydra-ts

Minimal example project for time series classification using [HYDRA](https://github.com/angus924/hydra/tree/main).

## Setup

1. Install [uv](https://github.com/astral-sh/uv) (if not already installed):
   ```sh
   pip install uv
   ```
2. Create and activate a virtual environment:
   ```sh
   uv venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```sh
   uv sync
   ```

## Usage

Run the main script:

```sh
uv run main.py
```

## Data

Place your ARFF datasets in the `datasets/Univariate/<DatasetName>/` folders. The script expects files like `Beef_TRAIN.arff` and `Beef_TEST.arff`.

## Project structure

- `main.py` - Example pipeline using HYDRA
- `hydra/` - original HYDRA implementation (as a submodule/library) tweaked to work in this setup
- `datasets/` - Place your ARFF data here

---

This project uses the HYDRA method by Angus Dempster et al. See the original [HYDRA paper](https://arxiv.org/abs/2203.13652) for details.
