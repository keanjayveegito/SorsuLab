import customtkinter as ctk
import pandas as pd

from pathlib import Path
from tkinter import messagebox, filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.regression import train_regression


class RegressionPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app = app
        self.df = self.app.dataset

        self.predictor_variables = []
        self.result = None
        self.canvas = None

        self.pack(fill="both", expand=True)

        self.create_interface()

    # --------------------------------------------------
    # MAIN INTERFACE
    # --------------------------------------------------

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

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        header.pack(fill="x", pady=(15, 20))

        ctk.CTkLabel(
            header,
            text="Regression Analysis",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text=(
                "Train a regression model to predict numerical values "
                "and evaluate its performance."
            ),
            font=("Arial", 14),
            text_color="#555555"
        ).pack(anchor="w", pady=(5, 0))

    # --------------------------------------------------
    # NO DATASET MESSAGE
    # --------------------------------------------------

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
        ).pack(anchor="w", pady=20)

    # --------------------------------------------------
    # DATASET SUMMARY
    # --------------------------------------------------

    def create_dataset_summary(self):

        section = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        section.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            section,
            text="Dataset Overview",
            font=("Arial", 19, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 12))

        cards = ctk.CTkFrame(
            section,
            fg_color="transparent"
        )

        cards.pack(fill="x")

        cards.grid_columnconfigure((0, 1, 2), weight=1)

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

    def create_summary_card(self, parent, title, value, column):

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

    # --------------------------------------------------
    # CONFIGURATION SECTION
    # --------------------------------------------------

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
        ).pack(anchor="w", pady=(0, 15))

        ctk.CTkLabel(
            self.configuration_frame,
            text="Target Column",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        self.numeric_columns = self.df.select_dtypes(
            include=["number"]
        ).columns.tolist()

        if not self.numeric_columns:

            ctk.CTkLabel(
                self.configuration_frame,
                text="No numerical target columns were found.",
                font=("Arial", 13),
                text_color="#000000"
            ).pack(anchor="w", pady=10)

            return

        self.target_dropdown = ctk.CTkOptionMenu(
            self.configuration_frame,
            values=self.numeric_columns,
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
                "to make predictions."
            ),
            font=("Arial", 12),
            text_color="#555555"
        ).pack(anchor="w", pady=(3, 8))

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
            text="Regression Algorithm",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        self.model_dropdown = ctk.CTkOptionMenu(
            self.configuration_frame,
            values=[
                "Linear Regression",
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
            text="Run Regression Analysis",
            command=self.run_regression,
            width=250,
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

    # --------------------------------------------------
    # PREDICTOR CHECKBOXES
    # --------------------------------------------------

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

        if not available_columns:

            ctk.CTkLabel(
                self.predictor_frame,
                text="No predictor columns available.",
                text_color="#555555"
            ).pack(anchor="w")

            return

        self.select_all_variable = ctk.BooleanVar(value=False)

        ctk.CTkCheckBox(
            self.predictor_frame,
            text="Select All Predictors",
            variable=self.select_all_variable,
            command=self.toggle_all_predictors,
            text_color="#000000",
            fg_color="#800000",
            hover_color="#5C0000",
            border_color="#800000"
        ).pack(anchor="w", pady=(0, 8))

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

            checkbox.pack(anchor="w", pady=4)

            self.predictor_variables.append(
                (column, variable)
            )

            self.predictor_checkboxes.append(checkbox)

    def toggle_all_predictors(self):

        select_all = self.select_all_variable.get()

        for column, variable in self.predictor_variables:
            variable.set(select_all)

    def on_target_changed(self, selected_target):

        self.result = None

        self.create_predictor_checkboxes()
        self.clear_results()

    # --------------------------------------------------
    # RUN REGRESSION
    # --------------------------------------------------

    def run_regression(self):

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

            self.result = train_regression(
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
                "Regression Error",
                str(error)
            )

        finally:

            self.run_button.configure(
                state="normal",
                text="Run Regression Analysis"
            )

    # --------------------------------------------------
    # RESULTS SECTION
    # --------------------------------------------------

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
            text="Regression Results",
            font=("Arial", 19, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.results_frame,
            text=(
                "Run the regression analysis to view the "
                "model evaluation results."
            ),
            font=("Arial", 13),
            text_color="#555555"
        ).pack(anchor="w", pady=(5, 10))

    def clear_results(self):

        if hasattr(self, "results_frame"):

            for widget in self.results_frame.winfo_children():
                widget.destroy()

            ctk.CTkLabel(
                self.results_frame,
                text="Regression Results",
                font=("Arial", 19, "bold"),
                text_color="#000000"
            ).pack(anchor="w")

            ctk.CTkLabel(
                self.results_frame,
                text=(
                    "Run the regression analysis to view "
                    "the model evaluation results."
                ),
                font=("Arial", 13),
                text_color="#555555"
            ).pack(anchor="w", pady=(5, 10))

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
        ).pack(anchor="w", pady=(15, 10))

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
        ).pack(anchor="w", pady=(0, 20))

        ctk.CTkLabel(
            self.results_frame,
            text="Evaluation Metrics",
            font=("Arial", 16, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 10))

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
            ("MAE", result["mae"]),
            ("MSE", result["mse"]),
            ("RMSE", result["rmse"]),
            ("R²", result["r2"])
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

        # R2 interpretation

        r2 = result["r2"]

        if r2 >= 0.9:
            interpretation = (
                "The model explains a high proportion of the "
                "variation in the target values."
            )
        elif r2 >= 0.7:
            interpretation = (
                "The model explains a substantial proportion "
                "of the variation in the target values."
            )
        elif r2 >= 0.4:
            interpretation = (
                "The model has moderate explanatory performance."
            )
        else:
            interpretation = (
                "The model has limited explanatory performance. "
                "Consider reviewing the predictors and dataset."
            )

        ctk.CTkLabel(
            self.results_frame,
            text=f"R² Interpretation: {interpretation}",
            font=("Arial", 13),
            text_color="#000000",
            wraplength=850,
            justify="left"
        ).pack(anchor="w", pady=15)

        # Export button

        ctk.CTkButton(
            self.results_frame,
            text="Export Regression Results",
            command=self.export_results,
            width=250,
            height=40,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", pady=(5, 15))

        # Actual vs Predicted chart

        self.create_actual_vs_predicted_chart()

    # --------------------------------------------------
    # EXPORT REGRESSION RESULTS
    # --------------------------------------------------

    def export_results(self):

        if self.result is None:

            messagebox.showwarning(
                "No Results",
                "Please run a regression analysis first."
            )

            return

        try:

            result = self.result

            # Prepare prediction data

            actual = pd.Series(
                result["actual_values"]
            ).reset_index(drop=True)

            predicted = pd.Series(
                result["predicted_values"]
            ).reset_index(drop=True)

            if len(actual) != len(predicted):

                raise ValueError(
                    "The actual and predicted values have "
                    "different numbers of records."
                )

            predictions_df = pd.DataFrame({
                "Actual Value": actual,
                "Predicted Value": predicted,
                "Prediction Error": actual - predicted,
                "Absolute Error": (actual - predicted).abs()
            })

            # Prepare metrics data

            metrics_df = pd.DataFrame({
                "Metric": [
                    "Algorithm",
                    "Target Column",
                    "Predictor Columns",
                    "Training Records",
                    "Testing Records",
                    "Removed Rows (Missing Target)",
                    "MAE",
                    "MSE",
                    "RMSE",
                    "R2"
                ],
                "Value": [
                    result["model_type"],
                    result["target_column"],
                    ", ".join(result["feature_columns"]),
                    result["training_rows"],
                    result["testing_rows"],
                    result["removed_target_rows"],
                    result["mae"],
                    result["mse"],
                    result["rmse"],
                    result["r2"]
                ]
            })

            # Ask user where to save the predictions CSV

            file_path = filedialog.asksaveasfilename(
                title="Export Regression Results",
                defaultextension=".csv",
                initialfile="regression_predictions.csv",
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

            # Export both CSV files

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

            messagebox.showinfo(
                "Export Successful",
                (
                    "Regression results exported successfully!\n\n"
                    f"Predictions:\n{predictions_path}\n\n"
                    f"Metrics:\n{metrics_path}"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                f"Unable to export regression results:\n\n{error}"
            )

    # --------------------------------------------------
    # ACTUAL VS PREDICTED CHART
    # --------------------------------------------------

    def create_actual_vs_predicted_chart(self):

        ctk.CTkLabel(
            self.results_frame,
            text="Actual vs. Predicted Values",
            font=("Arial", 16, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(20, 10))

        figure = Figure(
            figsize=(8, 5),
            dpi=100
        )

        axis = figure.add_subplot(111)

        actual = self.result["actual_values"]
        predicted = self.result["predicted_values"]

        axis.scatter(
            actual,
            predicted,
            alpha=0.7
        )

        minimum = min(
            actual.min(),
            predicted.min()
        )

        maximum = max(
            actual.max(),
            predicted.max()
        )

        axis.plot(
            [minimum, maximum],
            [minimum, maximum],
            linestyle="--"
        )

        axis.set_title(
            "Actual vs. Predicted Values"
        )

        axis.set_xlabel(
            "Actual Values"
        )

        axis.set_ylabel(
            "Predicted Values"
        )

        axis.grid(True)

        figure.tight_layout()

        self.canvas = FigureCanvasTkAgg(
            figure,
            master=self.results_frame
        )

        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill="x",
            pady=(5, 20)
        )