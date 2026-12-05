# ROGII Wellbore Curves Recognition

Kaggle competition workspace for tracing curves on scanned well-log images.

- Competition: [ROGII Wellbore Curves Recognition](https://www.kaggle.com/competitions/rogii-2-wellbore-curve-tracing)
- Competition ID: `rogii-2-wellbore-curve-tracing`
- Metric: Curve-PQ
- Task: predict each annotated curve as a polyline from a scanned raster image.

## Setup

Install dependencies with `uv sync`. Configure Kaggle credentials locally in `.kaggle/kaggle.json`; this directory is ignored by Git.

## Download data

Run the provided Kaggle CLI wrapper from the project root:

```bash
bash l_experiments/exp000/download.sh
```

The archive is saved under `data/raw/`. Data, outputs, model weights, and credentials are excluded from Git. Review the competition page for the current data format, rules, and submission schema.

## Layout

- `configs/`: shared configuration
- `doc/`: competition and dataset notes
- `g_experiments/`: GPU experiments
- `l_experiments/`: local experiments
- `src/`: shared source code
- `data/`, `outputs/`, model directories: local artifacts, ignored by Git
