
import customtkinter as ctk


class HelpManualPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app = app

        self.pack(fill="both", expand=True)

        self.create_interface()

    # --------------------------------------------------
    # MAIN INTERFACE
    # --------------------------------------------------

    def create_interface(self):

        self.scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#FFFFFF"
        )

        self.scrollable_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        self.create_header()
        self.create_welcome_section()
        self.create_manual_sections()

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def create_header(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Help / User Manual",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(10, 5)
        )

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Learn how to install, navigate, and use SorSU DataLab.",
            font=("Arial", 13),
            text_color="#555555"
        ).pack(
            anchor="w",
            pady=(0, 20)
        )

    # --------------------------------------------------
    # WELCOME SECTION
    # --------------------------------------------------

    def create_welcome_section(self):

        frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000",
            corner_radius=8
        )

        frame.pack(
            fill="x",
            pady=(0, 25)
        )

        ctk.CTkLabel(
            frame,
            text="Welcome to SorSU DataLab!",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        ctk.CTkLabel(
            frame,
            text=(
                "SorSU DataLab is a desktop data analysis application "
                "designed to help users import datasets, explore data, "
                "perform data preparation, create new features, run "
                "machine-learning analyses, and visualize results "
                "without requiring programming knowledge.\n\n"
                "This manual provides instructions for using the "
                "application and understanding its analysis results."
            ),
            font=("Arial", 13),
            text_color="#333333",
            wraplength=850,
            justify="left"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 20)
        )

    # --------------------------------------------------
    # MANUAL SECTIONS
    # --------------------------------------------------

    def create_manual_sections(self):

        sections = [

            (
                "1. System Requirements",
                [
                    "Operating System: Windows 10 or Windows 11 is recommended.",

                    "Programming Language: Python 3.13.",

                    "Development Environment: Visual Studio Code or another "
                    "Python-compatible environment.",

                    "Required Libraries: CustomTkinter, Pandas, NumPy, "
                    "Scikit-learn, Matplotlib, Seaborn, Pillow, and OpenPyXL.",

                    "Hardware: A computer with sufficient memory and storage "
                    "to load and process the selected dataset."
                ]
            ),

            (
                "2. Installation and Launching",
                [
                    "Install Python on your computer.",

                    "Open the SorSU DataLab project folder using Visual Studio Code.",

                    "Open the integrated terminal.",

                    "Create a virtual environment using: "
                    "python -m venv venv",

                    "Activate the virtual environment in Windows PowerShell using: "
                    ".\\venv\\Scripts\\Activate.ps1",

                    "Install the required libraries using: "
                    "pip install customtkinter pandas numpy scikit-learn "
                    "matplotlib seaborn pillow openpyxl",

                    "After installation, launch the application using: "
                    "python main.py",

                    "The SorSU DataLab dashboard should appear after the "
                    "application starts successfully."
                ]
            ),

            (
                "3. Navigating the Application",
                [
                    "Dashboard: Displays an overview of the currently loaded dataset.",

                    "Import Dataset: Allows users to select and load a CSV file.",

                    "Data Explorer: Displays dataset information, previews records, "
                    "and provides exploratory charts.",

                    "Data Preparation: Configures missing-value handling, "
                    "duplicate removal, scaling, and encoding.",

                    "Feature Engineering: Creates additional features from "
                    "existing dataset columns.",

                    "Regression: Performs numerical prediction.",

                    "Classification: Predicts categories or class labels.",

                    "Clustering: Groups similar records without requiring a target column.",

                    "Visualization: Creates and exports charts.",

                    "Help / User Manual: Provides instructions and explanations "
                    "for using the application."
                ]
            ),

            (
                "4. Dataset Requirements",
                [
                    "The application currently supports CSV datasets.",

                    "The first row should contain the column names.",

                    "Each subsequent row should represent one observation or record.",

                    "Use consistent data types within each column whenever possible.",

                    "Numerical columns should contain valid numerical values.",

                    "Categorical columns should contain meaningful labels or categories.",

                    "Missing values should be represented consistently.",

                    "Avoid unnecessary identifier columns when performing "
                    "machine-learning analyses.",

                    "Use datasets that you own or are authorized to analyze.",

                    "For initial testing, use the sample datasets provided "
                    "with the project."
                ]
            ),

            (
                "5. Importing a Dataset",
                [
                    "Open the Import Dataset page.",

                    "Click Browse to locate a CSV file.",

                    "Select the dataset you want to analyze.",

                    "Wait for the application to load the dataset.",

                    "Review the dataset preview.",

                    "Check the total number of rows and columns.",

                    "Review the missing-value information and column data types.",

                    "If the file cannot be loaded, check its format and contents "
                    "before importing it again."
                ]
            ),

            (
                "6. Dashboard",
                [
                    "Open the Dashboard from the sidebar.",

                    "The dashboard provides an overview of the currently loaded dataset.",

                    "Total Rows indicates the number of records.",

                    "Total Columns indicates the number of variables.",

                    "Missing Values indicates the total number of empty values.",

                    "Duplicate Rows indicates the number of repeated records.",

                    "Import a dataset first to display its information."
                ]
            ),

            (
                "7. Data Exploration",
                [
                    "Open Data Explorer after importing a dataset.",

                    "Review the dataset overview.",

                    "Inspect the first 100 records in the preview table.",

                    "Review column names, data types, missing values, and unique values.",

                    "Use the available chart options to explore the dataset.",

                    "Histogram: Displays the distribution of numerical values.",

                    "Bar Chart: Compares values across categories.",

                    "Scatter Plot: Displays the relationship between two numerical variables.",

                    "Box Plot: Helps identify distributions and potential outliers."
                ]
            ),

            (
                "8. Data Preparation",
                [
                    "Open Data Preparation.",

                    "Review the missing-value summary before selecting settings.",

                    "Numeric Imputation determines how missing numerical values are handled.",

                    "Median replaces missing numerical values with the median.",

                    "Mean replaces missing numerical values with the average.",

                    "Most Frequent replaces missing values with the most common value.",

                    "Categorical Imputation determines how missing categorical values are handled.",

                    "Constant replaces missing categorical values with a constant value.",

                    "Drop Rows removes records containing missing categorical predictor values "
                    "when a machine-learning model is executed.",

                    "Standardization adjusts numerical features using their mean and standard deviation.",

                    "Min-Max Scaling adjusts numerical values to a specified range.",

                    "No Scaling leaves numerical feature values unchanged.",

                    "One-Hot Encoding converts categories into separate binary columns.",

                    "Ordinal Encoding converts categories into numerical representations.",

                    "Click Save Settings after changing the preprocessing options.",

                    "Use Remove Duplicates to permanently remove repeated records "
                    "from the current dataset.",

                    "Use Export Dataset to save the current dataset as a CSV file.",

                    "Important: Preprocessing settings configure model execution. "
                    "They do not permanently modify the imported dataset. "
                    "Duplicate removal does modify the current working dataset."
                ]
            ),

            (
                "9. Feature Engineering",
                [
                    "Open Feature Engineering.",

                    "Feature engineering creates new variables using existing columns.",

                    "Select the numerical columns required for the operation.",

                    "Choose Addition, Subtraction, Multiplication, or Division.",

                    "Provide a name for the generated feature.",

                    "Click the appropriate button to create the new feature.",

                    "You can also select a date column to extract Year, Month, or Day.",

                    "Review the dataset after creating a feature.",

                    "Generated features are added to the current working dataset.",

                    "Avoid using information that would not be available at prediction "
                    "time when creating features for machine-learning models."
                ]
            ),

            (
                "10. Regression Analysis",
                [
                    "Regression is used when the target variable contains numerical values.",

                    "Open the Regression page.",

                    "Select the numerical target column.",

                    "Choose the predictor variables that will be used for prediction.",

                    "Do not include the target column among the predictors.",

                    "Select an available algorithm: Linear Regression or Random Forest.",

                    "Choose the testing percentage.",

                    "Click Run Regression.",

                    "Review the training and testing record counts.",

                    "Review MAE, MSE, RMSE, and R-squared.",

                    "Examine the Actual vs Predicted visualization.",

                    "Use Export Regression Results to save the predictions and metrics.",

                    "The exported files can be opened using spreadsheet software."
                ]
            ),

            (
                "11. Classification Analysis",
                [
                    "Classification is used when predicting categories or class labels.",

                    "Open the Classification page.",

                    "Select the categorical target column.",

                    "Choose the predictor variables.",

                    "Do not include the target column among the predictors.",

                    "Select Logistic Regression or Random Forest.",

                    "Choose the testing percentage.",

                    "Click Run Classification.",

                    "Review Accuracy, Precision, Recall, and F1 Score.",

                    "Examine the confusion matrix to understand correct and incorrect predictions.",

                    "Review the classification report for class-level performance.",

                    "Use Export Classification Results to save predictions, metrics, "
                    "the classification report, and confusion matrix.",

                    "Classification requires sufficient examples of each class "
                    "for a valid training and testing split."
                ]
            ),

            (
                "12. Clustering Analysis",
                [
                    "Clustering groups similar records without requiring a target column.",

                    "Open the Clustering page.",

                    "Select the numerical or categorical features to use for grouping.",

                    "Avoid selecting identifier columns such as id or record_id.",

                    "Select K-Means as the clustering algorithm.",

                    "Choose the desired number of clusters.",

                    "Click Run Clustering.",

                    "Review the number of records assigned to each cluster.",

                    "Review the Silhouette Score and Inertia when available.",

                    "Examine the cluster visualization and assignment preview.",

                    "Use Export Clustering Results to save cluster assignments, "
                    "cluster summaries, metrics, and preprocessing settings.",

                    "Cluster labels represent groups created by the algorithm. "
                    "They do not automatically represent meaningful real-world categories."
                ]
            ),

            (
                "13. Data Visualization",
                [
                    "Open the Visualization page.",

                    "Choose the chart type.",

                    "Select the required columns.",

                    "Enter a descriptive chart title.",

                    "Click Generate Chart.",

                    "Review the generated visualization.",

                    "Use Save Chart to export the visualization.",

                    "Available export formats include PNG, JPEG, and PDF.",

                    "Choose chart types appropriate for the selected data."
                ]
            ),

            (
                "14. Understanding Evaluation Metrics",
                [
                    "MAE: Mean Absolute Error. Measures the average absolute difference "
                    "between actual and predicted numerical values. Lower is generally better.",

                    "MSE: Mean Squared Error. Measures the average squared prediction error. "
                    "Lower is generally better.",

                    "RMSE: Root Mean Squared Error. Expresses prediction error in the "
                    "same unit as the target variable. Lower is generally better.",

                    "R-squared: Measures how much variation in the target is explained "
                    "by the regression model. A value closer to 1 generally indicates "
                    "a better fit. It can also be negative.",

                    "Accuracy: The proportion of classification predictions that are correct.",

                    "Precision: The proportion of predictions for a class that are correct.",

                    "Recall: The proportion of actual instances of a class that are identified.",

                    "F1 Score: Combines precision and recall into one measure.",

                    "Confusion Matrix: Displays correct and incorrect classification "
                    "predictions for each class.",

                    "Silhouette Score: Measures how well-separated clusters are. "
                    "Values closer to 1 generally indicate better-separated clusters. "
                    "Values near 0 indicate overlapping clusters.",

                    "Inertia: Measures the within-cluster squared distances in K-Means. "
                    "It generally decreases as the number of clusters increases."
                ]
            ),

            (
                "15. Exporting Results",
                [
                    "Run the required analysis before attempting to export its results.",

                    "Click the corresponding Export button after the results appear.",

                    "Choose a destination folder and filename.",

                    "The application generates CSV files containing the analysis results.",

                    "Regression exports predictions and model metrics.",

                    "Classification exports predictions, metrics, classification report, "
                    "and confusion matrix.",

                    "Clustering exports assignments, cluster summary, metrics, "
                    "and preprocessing settings.",

                    "Use spreadsheet software to open and review the exported CSV files.",

                    "Exporting results does not automatically change the original dataset."
                ]
            ),

            (
                "16. Common Errors and Solutions",
                [
                    "No dataset loaded: Import a valid CSV file before starting an analysis.",

                    "Invalid CSV file: Check the file format, column headers, and contents.",

                    "Missing values: Review Data Preparation and select appropriate settings.",

                    "Target must be numeric: Regression requires a numerical target column.",

                    "Not enough class examples: Classification needs sufficient records "
                    "in each class.",

                    "No features selected: Select at least one predictor or clustering feature.",

                    "Invalid chart: Check whether the selected columns are compatible "
                    "with the chosen chart type.",

                    "Clustering error: Ensure that the selected features contain usable data "
                    "and enough distinct records.",

                    "Module not found: Activate the project virtual environment and install "
                    "the required libraries.",

                    "Application does not launch: Check the terminal for the error message "
                    "and verify that the project dependencies are installed.",

                    "Export error: Check that the destination folder is accessible "
                    "and the output file is not open in another application."
                ]
            ),

            (
                "17. Important Notes and Limitations",
                [
                    "The quality of analysis depends on the quality and suitability "
                    "of the dataset.",

                    "A high evaluation score does not guarantee that a model will "
                    "perform equally well on new data.",

                    "Correlation does not establish causation.",

                    "Regression and classification performance depends on the selected "
                    "target, predictors, data quality, and model.",

                    "Preprocessing settings can affect model performance.",

                    "Supervised model preprocessing is fitted using training data only "
                    "to help prevent data leakage.",

                    "Clustering results depend on feature selection, preprocessing, "
                    "and the chosen number of clusters.",

                    "A clustering visualization may use reduced dimensions and may not "
                    "show every relationship in the original dataset.",

                    "Always review the data and model results before drawing conclusions.",

                    "Use datasets that you own or are authorized to analyze."
                ]
            )
        ]

        for title, instructions in sections:

            self.create_manual_section(
                title,
                instructions
            )

    # --------------------------------------------------
    # CREATE INDIVIDUAL SECTION
    # --------------------------------------------------

    def create_manual_section(self, title, instructions):

        section = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000",
            corner_radius=8
        )

        section.pack(
            fill="x",
            pady=(0, 15)
        )

        ctk.CTkLabel(
            section,
            text=title,
            font=("Arial", 17, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 10)
        )

        for instruction in instructions:

            ctk.CTkLabel(
                section,
                text=f"• {instruction}",
                font=("Arial", 12),
                text_color="#333333",
                wraplength=850,
                justify="left"
            ).pack(
                anchor="w",
                padx=25,
                pady=4
            )

        ctk.CTkFrame(
            section,
            fg_color="transparent",
            height=10
        ).pack()
