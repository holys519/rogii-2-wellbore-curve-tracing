# Dataset Specification

# Dataset Notes

Consult the Kaggle competition Data tab for the authoritative archive names, schema, and updates.

## Local Placement

Download files into `data/raw/`; keep downloaded and extracted competition data out of Git.

```text
data/
└── raw/
```

## Checks After Data Download

- Inspect the supplied image, annotation, and evaluation-zone formats.
- Confirm the submission schema against the sample submission.
- Build validation splits that keep related wells together when appropriate.
- Preserve required curve identities and polyline ordering in submissions.

        | Archive | Size | Description |
| --- | ---: | --- |
| `train` | ~112 GB | Scanned well-log TIFF images with curve labels and masks |

        ## Local Placement

        ```text
        data/
        ├── raw/
        │   └── train
        ├── train_dataset/
        ├── evaluation_dataset/
        └── sample_submission/
        ```

        ## Checks After Data Upload

        - Verify CSV columns and relative file paths.
        - Inspect image shape, dtype, nodata, CRS, transform, and band order.
        - Inspect target distribution, missing values, negative values, and extreme values.
        - Design CV to reduce location/time leakage.
        - Preserve sample submission metadata when writing predictions.
