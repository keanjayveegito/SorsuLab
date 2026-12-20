
import customtkinter as ctk
import pandas as pd

from pathlib import Path
from tkinter import messagebox, filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from sklearn.metrics import ConfusionMatrixDisplay

from core.classification import train_classification


class ClassificationPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app = app
        self.df = self.app.dataset

        self.predictor_variables = []
        self.result = None
        self.canvas = None

        self.pack(fill="both", expand=True)

        self.create_interface()

    # ==============================================
    # MAIN INTERFACE
    # ==============================================

    def create_interface(self):

        self.scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#FFFFFF",
            scrollbar_button_color="#800000",
            scrollbar_button_hover_color="#5C0000"
        )

        self.scrollable_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.create_header()

        if self.df is None or self.df.empty:
            self.show_no_dataset_message()
            return

        self.create_dataset_summary()
        self.create_configuration_section()
        self.create_results_section()

    # ==============================================
    # HEADER
    # ==============================================

    def create_header(self):

        header = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            pady=(15, 20)
        )

        ctk.CTkLabel(
            header,
            text="Classification Analysis",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text=(
                "Train a classification model to predict "
                "categories and evaluate its performance."
            ),
            font=("Arial", 14),
            text_color="#555555"
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

    # ==============================================
    # NO DATASET MESSAGE
    # ==============================================

    def show_no_dataset_message(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text=(
                "No dataset is currently loaded.\n\n"
                "Please go to Import Dataset and select a CSV file."
            ),
            font=("Arial", 15),
            text_color="#000000",
            fg_color="transparent",
            justify="left"
        ).pack(
            anchor="w",
            pady=20
        )

    # ==============================================
    # DATASET SUMMARY
    # ==============================================

    def create_dataset_summary(self):

        section = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        section.pack(
            fill="x",
            pady=(0, 20)
        )

        ctk.CTkLabel(
            section,
            text="Dataset Overview",
            font=("Arial", 19, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        cards = ctk.CTkFrame(
            section,
            fg_color="transparent"
        )

        cards.pack(fill="x")

        cards.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        numeric_columns = self.df.select_dtypes(
            include=["number"]
        ).columns.tolist()

        self.create_summary_card(
            cards, "Total Rows", len(self.df), 0
        )

        self.create_summary_card(
            cards, "Total Columns", len(self.df.columns), 1
        )

        self.create_summary_card(
            cards, "Numeric Columns", len(numeric_columns), 2
        )

    def create_summary_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000",
            corner_radius=8
        )

        card.grid(
            row=0,
            column=column,
            padx=5,
            sticky="ew"
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 13),
            text_color="#555555"
        ).pack(pady=(12, 5))

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 23, "bold"),
            text_color="#000000"
        ).pack(pady=(0, 12))

    # ==============================================
    # CONFIGURATION
    # ==============================================

    def create_configuration_section(self):

        self.configuration_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        self.configuration_frame.pack(
            fill="x",
            pady=(0, 25)
        )

        ctk.CTkLabel(
            self.configuration_frame,
            text="Model Configuration",
            font=("Arial", 19, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        ctk.CTkLabel(
            self.configuration_frame,
            text="Target Column",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        self.target_columns = [
            column
            for column in self.df.columns
            if self.df[column].nunique(dropna=True) >= 2
            and self.df[column].nunique(dropna=True) < len(self.df) * 0.5
        ]

        if not self.target_columns:

            ctk.CTkLabel(
                self.configuration_frame,
                text="No suitable categorical target columns were found.",
                text_color="#000000"
            ).pack(anchor="w", pady=10)

            return

        self.target_dropdown = ctk.CTkOptionMenu(
            self.configuration_frame,
            values=self.target_columns,
            command=self.on_target_changed,
            width=250,
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.target_dropdown.pack(
            anchor="w",
            pady=(5, 15)
        )

        ctk.CTkLabel(
            self.configuration_frame,
            text="Predictor Columns",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.configuration_frame,
            text=(
                "Select the columns that the model will use "
                "to predict the target category."
            ),
            font=("Arial", 12),
            text_color="#555555"
        ).pack(
            anchor="w",
            pady=(3, 8)
        )

        self.predictor_frame = ctk.CTkFrame(
            self.configuration_frame,
            fg_color="transparent"
        )

        self.predictor_frame.pack(
            fill="x",
            pady=(0, 15)
        )

        self.create_predictor_checkboxes()

        ctk.CTkLabel(
            self.configuration_frame,
            text="Classification Algorithm",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        self.model_dropdown = ctk.CTkOptionMenu(
            self.configuration_frame,
            values=[
                "Logistic Regression",
                "Random Forest"
            ],
            width=250,
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.model_dropdown.pack(
            anchor="w",
            pady=(5, 15)
        )

        ctk.CTkLabel(
            self.configuration_frame,
            text="Testing Data Percentage",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        self.test_size_dropdown = ctk.CTkOptionMenu(
            self.configuration_frame,
            values=[
                "20%",
                "25%",
                "30%",
                "40%",
                "50%"
            ],
            width=250,
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.test_size_dropdown.set("20%")

        self.test_size_dropdown.pack(
            anchor="w",
            pady=(5, 20)
        )

        self.run_button = ctk.CTkButton(
            self.configuration_frame,
            text="Run Classification Analysis",
            command=self.run_classification,
            width=270,
            height=40,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            font=("Arial", 14, "bold")
        )

        self.run_button.pack(
            anchor="w",
            pady=(0, 10)
        )

    # ==============================================
    # PREDICTOR CHECKBOXES
    # ==============================================

    def create_predictor_checkboxes(self):

        for widget in self.predictor_frame.winfo_children():
            widget.destroy()

        self.predictor_variables = []

        selected_target = self.target_dropdown.get()

        available_columns = [
            column
            for column in self.df.columns
            if column != selected_target
        ]

        self.select_all_variable = ctk.BooleanVar(
            value=False
        )

        select_all = ctk.CTkCheckBox(
            self.predictor_frame,
            text="Select All Predictors",
            variable=self.select_all_variable,
            command=self.toggle_all_predictors,
            text_color="#000000",
            fg_color="#800000",
            hover_color="#5C0000",
            border_color="#800000"
        )

        select_all.pack(
            anchor="w",
            pady=(0, 8)
        )

        self.predictor_checkboxes = []

        for column in available_columns:

            variable = ctk.BooleanVar(value=True)

            checkbox = ctk.CTkCheckBox(
                self.predictor_frame,
                text=column,
                variable=variable,
                text_color="#000000",
                fg_color="#800000",
                hover_color="#5C0000",
                border_color="#800000"
            )

            checkbox.pack(
                anchor="w",
                pady=4
            )

            self.predictor_variables.append(
                (column, variable)
            )

            self.predictor_checkboxes.append(
                checkbox
            )

    def toggle_all_predictors(self):

        selected = self.select_all_variable.get()

        for column, variable in self.predictor_variables:
            variable.set(selected)

    def on_target_changed(self, selected_target):

        self.result = None

        self.create_predictor_checkboxes()

        self.clear_results()

    # ==============================================
    # RUN CLASSIFICATION
    # ==============================================

    def run_classification(self):

        selected_target = self.target_dropdown.get()

        selected_features = [
            column
            for column, variable in self.predictor_variables
            if variable.get()
        ]

        if not selected_features:

            messagebox.showwarning(
                "Missing Predictors",
                "Please select at least one predictor column."
            )

            return

        model_type = self.model_dropdown.get()

        test_size = (
            int(self.test_size_dropdown.get().replace("%", ""))
            / 100
        )

        self.run_button.configure(
            state="disabled",
            text="Training Model..."
        )

        self.update_idletasks()

        try:

            self.result = train_classification(
                df=self.df,
                target_column=selected_target,
                feature_columns=selected_features,
                test_size=test_size,
                random_state=42,
                model_type=model_type,
                preprocessing_settings=self.app.preprocessing_settings
            )

            self.display_results()

        except Exception as error:

            self.result = None

            messagebox.showerror(
                "Classification Error",
                str(error)
            )

        finally:

            self.run_button.configure(
                state="normal",
                text="Run Classification Analysis"
            )

    # ==============================================
    # RESULTS SECTION
    # ==============================================

    def create_results_section(self):

        self.results_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        self.results_frame.pack(
            fill="x",
            pady=(10, 20)
        )

        ctk.CTkLabel(
            self.results_frame,
            text="Classification Results",
            font=("Arial", 19, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.results_frame,
            text=(
                "Run the classification analysis to view "
                "the model evaluation results."
            ),
            font=("Arial", 13),
            text_color="#555555"
        ).pack(
            anchor="w",
            pady=(5, 10)
        )

    def clear_results(self):

        if hasattr(self, "results_frame"):

            for widget in self.results_frame.winfo_children():
                widget.destroy()

            ctk.CTkLabel(
                self.results_frame,
                text="Classification Results",
                font=("Arial", 19, "bold"),
                text_color="#000000"
            ).pack(anchor="w")

            ctk.CTkLabel(
                self.results_frame,
                text=(
                    "Run the classification analysis to view "
                    "the model evaluation results."
                ),
                font=("Arial", 13),
                text_color="#555555"
            ).pack(
                anchor="w",
                pady=(5, 10)
            )

    def display_results(self):

        self.clear_results()

        if self.result is None:
            return

        result = self.result

        ctk.CTkLabel(
            self.results_frame,
            text="Model Information",
            font=("Arial", 16, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(15, 10)
        )

        information = (
            f"Algorithm: {result['model_type']}\n"
            f"Target: {result['target_column']}\n"
            f"Predictors: {', '.join(result['feature_columns'])}\n"
            f"Training Records: {result['training_rows']}\n"
            f"Testing Records: {result['testing_rows']}\n"
            f"Rows Removed (Missing Target): "
            f"{result['removed_target_rows']}"
        )

        ctk.CTkLabel(
            self.results_frame,
            text=information,
            font=("Arial", 13),
            text_color="#000000",
            justify="left"
        ).pack(
            anchor="w",
            pady=(0, 20)
        )

        ctk.CTkLabel(
            self.results_frame,
            text="Evaluation Metrics",
            font=("Arial", 16, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        metrics_frame = ctk.CTkFrame(
            self.results_frame,
            fg_color="transparent"
        )

        metrics_frame.pack(fill="x")

        metrics_frame.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        metrics = [
            ("Accuracy", result["accuracy"]),
            ("Precision", result["precision"]),
            ("Recall", result["recall"]),
            ("F1 Score", result["f1_score"])
        ]

        for index, (name, value) in enumerate(metrics):

            card = ctk.CTkFrame(
                metrics_frame,
                fg_color="#FFFFFF",
                border_width=1,
                border_color="#800000",
                corner_radius=8
            )

            card.grid(
                row=0,
                column=index,
                padx=4,
                sticky="ew"
            )

            ctk.CTkLabel(
                card,
                text=name,
                font=("Arial", 13),
                text_color="#555555"
            ).pack(pady=(12, 5))

            ctk.CTkLabel(
                card,
                text=f"{value:.4f}",
                font=("Arial", 18, "bold"),
                text_color="#000000"
            ).pack(pady=(0, 12))

        # Export button

        ctk.CTkButton(
            self.results_frame,
            text="Export Classification Results",
            command=self.export_results,
            width=270,
            height=40,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            font=("Arial", 14, "bold")
        ).pack(
            anchor="w",
            pady=(15, 10)
        )

        self.create_confusion_matrix()
        self.create_classification_report()

    # ==============================================
    # EXPORT CLASSIFICATION RESULTS
    # ==============================================

    def export_results(self):

        if self.result is None:

            messagebox.showwarning(
                "No Results",
                "Please run a classification analysis first."
            )

            return

        try:

            result = self.result

            actual = pd.Series(
                result["actual_values"]
            ).reset_index(drop=True)

            predicted = pd.Series(
                result["predicted_values"]
            ).reset_index(drop=True)

            if len(actual) != len(predicted):

                raise ValueError(
                    "Actual and predicted values have "
                    "different numbers of records."
                )

            # Prediction results

            predictions_df = pd.DataFrame({
                "Actual Class": actual,
                "Predicted Class": predicted,
                "Prediction Result": [
                    "Correct" if actual_value == predicted_value
                    else "Incorrect"
                    for actual_value, predicted_value
                    in zip(actual, predicted)
                ]
            })

            # Evaluation metrics

            metrics_df = pd.DataFrame({
                "Metric": [
                    "Algorithm",
                    "Target Column",
                    "Predictor Columns",
                    "Training Records",
                    "Testing Records",
                    "Removed Rows (Missing Target)",
                    "Accuracy",
                    "Precision",
                    "Recall",
                    "F1 Score"
                ],
                "Value": [
                    result["model_type"],
                    result["target_column"],
                    ", ".join(result["feature_columns"]),
                    result["training_rows"],
                    result["testing_rows"],
                    result["removed_target_rows"],
                    result["accuracy"],
                    result["precision"],
                    result["recall"],
                    result["f1_score"]
                ]
            })

            # Classification report

            report = result["classification_report"]

            report_rows = []

            for label, values in report.items():

                if isinstance(values, dict):

                    report_rows.append({
                        "Class": str(label),
                        "Precision": values.get("precision", 0),
                        "Recall": values.get("recall", 0),
                        "F1 Score": values.get("f1-score", 0),
                        "Support": values.get("support", 0)
                    })

            report_df = pd.DataFrame(report_rows)

            # Confusion matrix

            confusion_matrix_df = pd.DataFrame(
                result["confusion_matrix"],
                index=[
                    f"Actual {label}"
                    for label in result["class_labels"]
                ],
                columns=[
                    f"Predicted {label}"
                    for label in result["class_labels"]
                ]
            )

            # Ask where to save

            file_path = filedialog.asksaveasfilename(
                title="Export Classification Results",
                defaultextension=".csv",
                initialfile="classification_predictions.csv",
                filetypes=[
                    ("CSV Files", "*.csv")
                ]
            )

            if not file_path:
                return

            predictions_path = Path(file_path)

            metrics_path = predictions_path.with_name(
                f"{predictions_path.stem}_metrics.csv"
            )

            report_path = predictions_path.with_name(
                f"{predictions_path.stem}_report.csv"
            )

            confusion_path = predictions_path.with_name(
                f"{predictions_path.stem}_confusion_matrix.csv"
            )

            # Save CSV files

            predictions_df.to_csv(
                predictions_path,
                index=False,
                encoding="utf-8-sig"
            )

            metrics_df.to_csv(
                metrics_path,
                index=False,
                encoding="utf-8-sig"
            )

            report_df.to_csv(
                report_path,
                index=False,
                encoding="utf-8-sig"
            )

            confusion_matrix_df.to_csv(
                confusion_path,
                encoding="utf-8-sig"
            )

            messagebox.showinfo(
                "Export Successful",
                (
                    "Classification results exported successfully!\n\n"
                    f"Predictions:\n{predictions_path}\n\n"
                    f"Metrics:\n{metrics_path}\n\n"
                    f"Classification Report:\n{report_path}\n\n"
                    f"Confusion Matrix:\n{confusion_path}"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                f"Unable to export classification results:\n\n{error}"
            )

    # ==============================================
    # CONFUSION MATRIX
    # ==============================================

    def create_confusion_matrix(self):

        ctk.CTkLabel(
            self.results_frame,
            text="Confusion Matrix",
            font=("Arial", 16, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(25, 10)
        )

        figure = Figure(
            figsize=(7, 5),
            dpi=100
        )

        axis = figure.add_subplot(111)

        display = ConfusionMatrixDisplay(
            confusion_matrix=self.result["confusion_matrix"],
            display_labels=self.result["class_labels"]
        )

        display.plot(
            ax=axis,
            cmap="Greys",
            colorbar=False,
            values_format="d"
        )

        axis.set_title("Classification Confusion Matrix")

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.results_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="x",
            pady=(5, 20)
        )

    # ==============================================
    # CLASSIFICATION REPORT
    # ==============================================

    def create_classification_report(self):

        ctk.CTkLabel(
            self.results_frame,
            text="Classification Report",
            font=("Arial", 16, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            pady=(15, 10)
        )

        report = self.result["classification_report"]

        table = ctk.CTkFrame(
            self.results_frame,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000"
        )

        table.pack(
            fill="x",
            pady=(0, 20)
        )

        headers = [
            "Class",
            "Precision",
            "Recall",
            "F1 Score",
            "Support"
        ]

        for column, header in enumerate(headers):

            ctk.CTkLabel(
                table,
                text=header,
                font=("Arial", 12, "bold"),
                text_color="#000000"
            ).grid(
                row=0,
                column=column,
                padx=10,
                pady=10,
                sticky="w"
            )

        row = 1

        for label in self.result["class_labels"]:

            values = report.get(label, {})

            row_values = [
                str(label),
                f"{values.get('precision', 0):.4f}",
                f"{values.get('recall', 0):.4f}",
                f"{values.get('f1-score', 0):.4f}",
                str(int(values.get('support', 0)))
            ]

            for column, value in enumerate(row_values):

                ctk.CTkLabel(
                    table,
                    text=value,
                    font=("Arial", 12),
                    text_color="#000000"
                ).grid(
                    row=row,
                    column=column,
                    padx=10,
                    pady=8,
                    sticky="w"
                )

            row += 1

        weighted = report.get("weighted avg", {})

        weighted_values = [
            "Weighted Avg",
            f"{weighted.get('precision', 0):.4f}",
            f"{weighted.get('recall', 0):.4f}",
            f"{weighted.get('f1-score', 0):.4f}",
            str(int(weighted.get('support', 0)))
        ]

        for column, value in enumerate(weighted_values):

            ctk.CTkLabel(
                table,
                text=value,
                font=("Arial", 12, "bold"),
                text_color="#000000"
            ).grid(
                row=row,
                column=column,
                padx=10,
                pady=10,
                sticky="w"
            )
