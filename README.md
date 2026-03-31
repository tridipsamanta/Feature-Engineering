# Feature Engineering Lab

This repository contains beginner-friendly Python examples for common feature engineering tasks used in machine learning projects.

Each script is standalone, creates a small in-memory dataset (or reads a local image), applies one transformation, and prints the result.

---

## 1) What You Will Learn

These scripts demonstrate:

- Missing value handling (mean, median, most-frequent, forward/backward fill)
- Categorical encoding (label encoding, one-hot encoding, target encoding)
- Numerical scaling and transformation (min-max scaling, z-score)
- Binning/discretization (equal-width, equal-frequency, custom bins)
- Polynomial and interaction feature generation
- Text feature engineering (tokenization, stemming, lemmatization, BoW, TF-IDF)
- Simple image transformation (horizontal/vertical flip)

---

## 2) Project Structure

### Missing Value Imputation

- `mean_imputation.py`: Fills missing numeric values using column mean (`SimpleImputer(strategy='mean')`).
- `median_imputation.py`: Fills missing numeric values using column median (`SimpleImputer(strategy='median')`).
- `most_frequent_imputation.py`: Fills missing values using most frequent value (works for numeric + categorical).
- `forward_and_backward_fill.py`: Uses forward fill first and then backward fill for remaining gaps.

### Categorical Encoding

- `level_encoding.py`: Label encodes categorical columns (`LabelEncoder`).
- `practice.py`: One-hot encodes categories using `OneHotEncoder`.
- `Target_encoding.py`: Uses `category_encoders.TargetEncoder` for target encoding.

### Scaling and Statistical Transformations

- `min_max_scaling.py`: Manual Min-Max scaling with NumPy formula.
- `min_max_2d.py`: Min-Max scaling on 2D features using `MinMaxScaler`.
- `z_scores.py`: Computes z-score normalization manually.

### Binning / Discretization

- `equal_width_binning.py`: Divides numeric values into equal-width bins (`pd.cut`).
- `equal_frequency_bining.py`: Divides into equal-frequency bins (`pd.qcut`).
- `custom_bining.py`: Creates custom bins using user-defined ranges and labels.

### Polynomial Features

- `polynomial_fe.py`: Creates polynomial + interaction features (`degree=2`).
- `polynomial_feature.py`: Demonstrates polynomial feature API with a minimal configuration.

### Text Processing and NLP Features

- `tokenization.py`: Tokenizes text into words using NLTK.
- `stemmed_text.py`: Applies stemming using `PorterStemmer`.
- `lemmatization.py`: Applies lemmatization using `WordNetLemmatizer`.
- `vectorization.py`: Converts text to Bag-of-Words features with `CountVectorizer`.
- `text_data_convert.py`: Another Bag-of-Words example using `CountVectorizer`.
- `tf-idf.py`: Converts text to TF-IDF features.
- `feature_extraction.py`: TF-IDF-based feature extraction example.

### Image Transformation

- `image_flip.py`: Horizontally flips `image_dog.jpg` and saves output.
- `image-flip_verticaly.py`: Vertically flips `image_dog.jpg` and saves output.

### Miscellaneous

- `practice.py`: Also useful as a quick one-hot-encoding demo.

---

## 3) Requirements

Use Python 3.9+ (3.10/3.11 recommended).

Install dependencies:

```bash
pip install pandas numpy scikit-learn nltk pillow category-encoders
```

---

## 4) Setup NLTK Data

Some NLP scripts download resources automatically. If needed, run once manually:

```python
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

---

## 5) How To Run

From this folder, run any script:

```bash
python mean_imputation.py
python level_encoding.py
python tf-idf.py
python image_flip.py
```

Each script prints before/after output in terminal.

---

## 6) Typical Workflow (Suggested Learning Order)

1. Start with missing value scripts (`mean_imputation.py`, `median_imputation.py`, `most_frequent_imputation.py`).
2. Move to encoding scripts (`level_encoding.py`, `practice.py`, `Target_encoding.py`).
3. Explore scaling and discretization (`min_max_scaling.py`, `min_max_2d.py`, `z_scores.py`, binning scripts).
4. Learn feature expansion (`polynomial_fe.py`).
5. Finish with text pipeline files (tokenization -> stemming/lemmatization -> vectorization/TF-IDF).

---

## 7) Notes and Cautions

- Most scripts are educational examples, not production pipelines.
- File naming has minor spelling inconsistencies (for example: `bining`, `verticaly`, `horaizontaly`).
- `Target_encoding.py` requires `category-encoders` package.
- Image scripts expect `image_dog.jpg` in the same directory.
- For real projects, split data into train/test before fitting transformers to avoid data leakage.

---

## 8) Suggested Improvements

If you want to evolve this lab into a mini project:

- Add command-line arguments (input file, output path, column names).
- Save transformed data to CSV files.
- Add train/test split examples with `Pipeline` and `ColumnTransformer`.
- Add evaluation scripts showing model accuracy impact before vs after feature engineering.
- Add a single end-to-end notebook that combines multiple techniques.

---

## 9) Quick Reference

- Missing values: `SimpleImputer`, `fillna`
- Categorical: `LabelEncoder`, `OneHotEncoder`, `TargetEncoder`
- Numerical: Min-Max formula, `MinMaxScaler`, z-score
- Binning: `pd.cut`, `pd.qcut`
- Text: tokenization, stemming, lemmatization, BoW, TF-IDF
- Image: PIL transpose flips

---

## 10) License / Usage

This lab appears to be for educational use. If sharing publicly, consider adding an explicit `LICENSE` file.
