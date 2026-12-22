# Student Performance Prediction

Predict a final score using a ridge regression model with standardized study hours, attendance percentage, and prior score. Report held-out MAE and RMSE alongside a training-mean baseline.

## Run the demo

Compare the model with a mean-score baseline on 60 held-out synthetic records.

Use the Run button in your editor or `python app.py` after installing the dependencies. The demo works from any working directory. Use `python app.py --help` to see the options for your own inputs.

## Setup

Use Python 3.13. From this project directory, create a virtual environment and install the dependencies.

```bash
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS or Linux.

```bash
python -m pip install -r requirements.txt
python app.py
```

## Example with explicit arguments

```bash
python app.py --evaluate
python app.py --predict 8 85 67
python -m unittest discover -v
```

## Data

`data/students.csv` contains 240 synthetic rows. Recreate it with `python generate_data.py`. Pass `--data path/to/students.csv` for a CSV with `study_hours`, `attendance`, `prior_score`, and `final_score` columns. Use only variables available before the final score is known.

## Limitations

The dataset is generated from a known linear rule plus random noise. Holdout performance reflects that rule. Self-reported data and real school populations can differ. Do not use predictions for grades, admissions, or disciplinary decisions.

## Attribution

Project code and fictional fixtures were created with AI assistance for this portfolio. No third-party dataset or pretrained model is bundled. Libraries used include [scikit-learn](https://scikit-learn.org/). Each library retains its own license.
