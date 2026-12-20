# SorSU DataLab

### A Desktop-Based Data Analysis and Machine Learning Application

**SorSU DataLab** is a Python-based desktop application designed to help users import, explore, prepare, analyze, and visualize datasets without requiring advanced programming knowledge.

The application provides an accessible graphical interface for performing data preprocessing, feature engineering, regression, classification, clustering, and exploratory data visualization.

---

## 1. Project Features

### Dataset Import
- Import CSV datasets.
- Preview imported records.
- Display dataset dimensions.
- Identify column data types.
- Display missing values and duplicate records.

### Data Exploration
- View dataset information.
- Inspect records and column summaries.
- Generate exploratory visualizations.
- Examine numerical and categorical variables.

### Data Preparation
- Handle missing numerical values.
- Handle missing categorical values.
- Remove duplicate records.
- Apply numerical scaling.
- Apply categorical encoding.
- Export the prepared working dataset.

### Feature Engineering
- Create new numerical features.
- Perform addition, subtraction, multiplication, and division.
- Extract year, month, and day from date columns.

### Regression
- Perform numerical prediction.
- Linear Regression.
- Random Forest Regression.
- Evaluate models using MAE, MSE, RMSE, and R-squared.
- Export predictions and evaluation metrics.

### Classification
- Predict categorical outcomes.
- Logistic Regression.
- Random Forest Classification.
- Evaluate models using Accuracy, Precision, Recall, and F1 Score.
- Display confusion matrices and classification reports.
- Export classification results.

### Clustering
- Group similar records using K-Means.
- Configure the number of clusters.
- Display cluster distribution.
- Calculate Silhouette Score when applicable.
- Display cluster visualizations.
- Export cluster assignments and evaluation information.

### Data Visualization
- Generate histograms.
- Generate bar charts.
- Generate scatter plots.
- Generate box plots.
- Generate line charts.
- Generate correlation heatmaps.
- Export charts as PNG, JPEG, or PDF.

### Help / User Manual
- Application usage instructions.
- Dataset requirements.
- Machine-learning workflow explanations.
- Evaluation metric descriptions.
- Common errors and solutions.

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CustomTkinter | Graphical user interface |
| Pandas | Dataset manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine-learning algorithms |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Pillow | Image handling |
| OpenPyXL | Spreadsheet support |

---

## 3. System Requirements

- Windows 10 or Windows 11
- Python 3.13
- Visual Studio Code or another Python-compatible IDE
- Internet connection for initial dependency installation
- Sufficient memory and storage for the datasets being analyzed

---

## 4. Installation

### Step 1: Download or Extract the Project

Place the SorSU DataLab project folder in your preferred directory.

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

### Step 3: Create a Virtual Environment

Open the terminal and execute:

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### Step 5: Install Dependencies

Execute:

```bash
pip install -r requirements.txt
```

If the requirements file is not available, install the dependencies directly:

```bash
pip install customtkinter pandas numpy scikit-learn matplotlib seaborn pillow openpyxl
```

---

## 5. Running the Application

After installing the required dependencies, execute:

```bash
python main.py
```

The SorSU DataLab application dashboard should appear.

---

## 6. Project Structure

```text
SorSU-DataLab/
│
├── assets/
│   └── Application images and logos
│
├── data/
│   └── Sample datasets
│
├── gui/
│   ├── dashboard.py
│   ├── import_data.py
│   ├── data_explorer.py
│   ├── data_preparation.py
│   ├── feature_engineering.py
│   ├── regression.py
│   ├── classification.py
│   ├── clustering.py
│   ├── visualization.py
│   └── help_manual.py
│
├── core/
│   ├── data_loader.py
│   ├── data_preparation.py
│   ├── feature_engineering.py
│   ├── regression.py
│   ├── classification.py
│   └── clustering.py
│
├── utils/
│
├── documentation/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 7. Sample Datasets

The project includes sample datasets for testing the application's machine-learning modules.

| Dataset | Intended Analysis | Target |
|---|---|---|
| regression_sample.csv | Regression | price_index |
| classification_sample.csv | Classification | learning_outcome |
| clustering_sample.csv | Clustering | No target required |

Users may also import their own compatible CSV datasets.

---

## 8. Machine-Learning Workflows

### Regression Workflow

1. Import a dataset.
2. Open Data Preparation and configure preprocessing.
3. Open Regression.
4. Select a numerical target.
5. Select predictor variables.
6. Choose an algorithm and testing percentage.
7. Run the analysis.
8. Review evaluation metrics and visualizations.
9. Export the results.

### Classification Workflow

1. Import a dataset.
2. Configure preprocessing.
3. Open Classification.
4. Select a categorical target.
5. Select predictor variables.
6. Choose an algorithm and testing percentage.
7. Run the analysis.
8. Review the evaluation metrics and confusion matrix.
9. Export the results.

### Clustering Workflow

1. Import a dataset.
2. Configure preprocessing.
3. Open Clustering.
4. Select the features to use.
5. Choose the number of clusters.
6. Run clustering.
7. Review cluster distribution and visualization.
8. Export the clustering results.

---

## 9. Important Notes

- The application currently supports CSV dataset imports.
- Dataset quality affects analysis results.
- Regression requires a numerical target.
- Classification requires a categorical target with sufficient examples.
- Clustering does not require a target column.
- Identifier columns should generally be excluded from model predictors.
- Preprocessing settings are applied during model execution.
- Supervised preprocessing is fitted using training data to help prevent data leakage.
- Machine-learning results should be interpreted carefully.

---

## 10. Project Purpose

SorSU DataLab aims to make basic data analysis and machine-learning workflows more accessible to users who do not have extensive programming experience.

By combining dataset exploration, preparation, machine-learning algorithms, and visualization in one desktop application, the project provides an integrated environment for learning and performing data analysis.

---

**Project:** SorSU DataLab  
**Platform:** Desktop Application  
**Language:** Python  
**Institution:** Sorsogon State University