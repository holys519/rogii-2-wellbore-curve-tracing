# exp001: Empty prediction submission baseline

This first baseline copies the competition's sample submission IDs and emits
an empty curve list (`[]`) for every test well. It verifies CSV serialization,
ID coverage, ZIP packaging, and Kaggle submission. It is an explicit zero-score
reference, not a trained model.

## Create the submission

From the project root:

```bash
python3 l_experiments/exp001/make_submission.py
```

The generated archive is written to `outputs/exp001/submission.csv.zip`.
