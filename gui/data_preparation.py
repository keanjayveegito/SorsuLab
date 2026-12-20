import customtkinter as ctk
import tkinter as tk
import os

from tkinter import ttk, messagebox, filedialog

from core.data_preparation import (
    get_missing_value_summary,
    remove_duplicate_rows,
    get_preprocessing_summary
)


class DataPreparationPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(
            parent,
            fg_color="#FFFFFF",
            corner_radius=0
        )

        self.app = app

        self.settings = self.app.preprocessing_settings.copy()

        # Support the old setting name from previous versions.
        if self.settings.get("scaling") == "None":
            self.settings["scaling"] = "No Scaling"

        self.setting_dropdowns = {}

        # Scrollable page container
        self.scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=0,
            scrollbar_button_color="#800000",
            scrollbar_button_hover_color="#5C0000"
        )

        self.scrollable_frame.pack(
            fill="both",
            expand=True,
            padx=0,
            pady=0
        )

        self.create_interface()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def create_interface(self):

        parent = self.scrollable_frame

        title = ctk.CTkLabel(
            parent,
            text="Data Preparation",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(25, 5)
        )

        description = ctk.CTkLabel(
            parent,
            text="Clean and configure preprocessing for your dataset.",
            font=("Arial", 13),
            text_color="#555555"
        )

        description.pack(
            anchor="w",
            padx=30,
            pady=(0, 15)
        )

        if self.app.dataset is None:

            self.show_no_dataset_message(parent)
            return

        self.create_dataset_summary(parent)
        self.create_missing_values_section(parent)
        self.create_cleaning_section(parent)
        self.create_preprocessing_section(parent)
        self.create_summary_section(parent)
        self.create_export_section(parent)

    # ==========================================
    # NO DATASET MESSAGE
    # ==========================================

    def show_no_dataset_message(self, parent):

        message = ctk.CTkLabel(
            parent,
            text="No dataset imported yet.\n\n"
                 "Please import a CSV dataset first.",
            font=("Arial", 18),
            text_color="#000000",
            justify="center"
        )

        message.pack(
            fill="x",
            padx=30,
            pady=40
        )

    # ==========================================
    # DATASET SUMMARY
    # ==========================================

    def create_dataset_summary(self, parent):

        df = self.app.dataset

        frame = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000"
        )

        frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        filename = (
            self.app.dataset_path.replace("\\", "/").split("/")[-1]
            if self.app.dataset_path
            else "Imported Dataset"
        )

        information = (
            f"Dataset: {filename}\n"
            f"Rows: {len(df)}\n"
            f"Columns: {len(df.columns)}\n"
            f"Missing Values: {int(df.isna().sum().sum())}\n"
            f"Duplicate Rows: {int(df.duplicated().sum())}"
        )

        label = ctk.CTkLabel(
            frame,
            text=information,
            font=("Arial", 13),
            text_color="#000000",
            justify="left"
        )

        label.pack(
            anchor="w",
            padx=20,
            pady=15
        )

    # ==========================================
    # MISSING VALUE SUMMARY
    # ==========================================

    def create_missing_values_section(self, parent):

        title = ctk.CTkLabel(
            parent,
            text="Missing Value Summary",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(20, 5)
        )

        frame = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF"
        )

        frame.pack(
            fill="x",
            padx=30,
            pady=5
        )

        self.missing_table = ttk.Treeview(
            frame,
            columns=("column", "missing", "percentage"),
            show="headings",
            height=5
        )

        self.missing_table.heading(
            "column",
            text="Column"
        )

        self.missing_table.heading(
            "missing",
            text="Missing Values"
        )

        self.missing_table.heading(
            "percentage",
            text="Percentage"
        )

        self.missing_table.column(
            "column",
            width=200
        )

        self.missing_table.column(
            "missing",
            width=150,
            anchor="center"
        )

        self.missing_table.column(
            "percentage",
            width=150,
            anchor="center"
        )

        self.missing_table.pack(
            fill="x",
            padx=5,
            pady=5
        )

        self.refresh_missing_table()

    def refresh_missing_table(self):

        self.missing_table.delete(
            *self.missing_table.get_children()
        )

        summary = get_missing_value_summary(
            self.app.dataset
        )

        for item in summary:

            self.missing_table.insert(
                "",
                "end",
                values=(
                    item["column"],
                    item["missing"],
                    f"{item['percentage']}%"
                )
            )

    # ==========================================
    # DATA CLEANING
    # ==========================================

    def create_cleaning_section(self, parent):

        title = ctk.CTkLabel(
            parent,
            text="Data Cleaning",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(20, 5)
        )

        frame = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000"
        )

        frame.pack(
            fill="x",
            padx=30,
            pady=5
        )

        description = ctk.CTkLabel(
            frame,
            text="Remove duplicate records from the imported dataset.",
            text_color="#000000",
            font=("Arial", 13)
        )

        description.pack(
            side="left",
            padx=15,
            pady=15
        )

        remove_button = ctk.CTkButton(
            frame,
            text="Remove Duplicates",
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            command=self.remove_duplicates
        )

        remove_button.pack(
            side="right",
            padx=15,
            pady=10
        )

    def remove_duplicates(self):

        df = self.app.dataset

        cleaned_df, removed_rows = remove_duplicate_rows(df)

        if removed_rows == 0:

            messagebox.showinfo(
                "Information",
                "No duplicate records were found."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Cleaning",
            f"Found {removed_rows} duplicate rows.\n\n"
            "Do you want to remove them?"
        )

        if not confirm:
            return

        self.app.dataset = cleaned_df.reset_index(drop=True)

        self.app.preprocessing_history.append({
            "operation": "Duplicate Removal",
            "details": f"{removed_rows} duplicate rows removed."
        })

        messagebox.showinfo(
            "Cleaning Complete",
            f"Successfully removed {removed_rows} duplicate rows."
        )

        self.refresh_page()

    # ==========================================
    # PREPROCESSING SETTINGS
    # ==========================================

    def create_preprocessing_section(self, parent):

        section = ctk.CTkFrame(
            parent,
            fg_color="#F5F5F5",
            corner_radius=10
        )

        section.pack(
            fill="x",
            padx=25,
            pady=15
        )

        ctk.CTkLabel(
            section,
            text="Preprocessing Settings",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 10)
        )

        settings_frame = ctk.CTkFrame(
            section,
            fg_color="transparent"
        )

        settings_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # Numeric imputation
        self.create_setting_dropdown(
            settings_frame,
            "Numeric Missing Values",
            "numeric_imputation",
            ["Median", "Mean", "Most Frequent"],
            0,
            0
        )

        # Categorical imputation
        self.create_setting_dropdown(
            settings_frame,
            "Categorical Missing Values",
            "categorical_imputation",
            ["Most Frequent", "Constant", "Drop Rows"],
            0,
            1
        )

        # Numeric scaling
        self.create_setting_dropdown(
            settings_frame,
            "Numeric Scaling",
            "scaling",
            [
                "Standardization",
                "Min-Max Scaling",
                "No Scaling"
            ],
            1,
            0
        )

        # Categorical encoding
        self.create_setting_dropdown(
            settings_frame,
            "Categorical Encoding",
            "encoding",
            [
                "One-Hot Encoding",
                "Ordinal Encoding"
            ],
            1,
            1
        )

        # Save button
        ctk.CTkButton(
            section,
            text="Save Settings",
            command=self.save_settings,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            height=40
        ).pack(
            anchor="e",
            padx=20,
            pady=(10, 20)
        )

    # ==========================================
    # DROPDOWN COMPONENT
    # ==========================================

    def create_setting_dropdown(
        self,
        parent,
        label,
        setting_key,
        options,
        row,
        column
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        frame.grid(
            row=row,
            column=column,
            padx=10,
            pady=10,
            sticky="ew"
        )

        parent.grid_columnconfigure(
            column,
            weight=1
        )

        ctk.CTkLabel(
            frame,
            text=label,
            text_color="#000000",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        current_value = self.settings.get(
            setting_key,
            options[0]
        )

        if current_value not in options:
            current_value = options[0]

        dropdown = ctk.CTkOptionMenu(
            frame,
            values=options,
            variable=ctk.StringVar(
                value=current_value
            ),
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF",
            dropdown_fg_color="#FFFFFF",
            dropdown_text_color="#000000"
        )

        dropdown.pack(fill="x")

        self.setting_dropdowns[setting_key] = dropdown

    # ==========================================
    # SAVE SETTINGS
    # ==========================================

    def save_settings(self):

        for key, dropdown in self.setting_dropdowns.items():
            self.settings[key] = dropdown.get()

        self.app.preprocessing_settings = self.settings.copy()

        self.update_summary()

        messagebox.showinfo(
            "Settings Saved",
            "Your preprocessing settings have been saved successfully."
        )

    # ==========================================
    # PREPROCESSING SUMMARY
    # ==========================================

    def create_summary_section(self, parent):

        title = ctk.CTkLabel(
            parent,
            text="Preprocessing Summary",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(20, 5)
        )

        self.summary_box = ctk.CTkTextbox(
            parent,
            height=260,
            fg_color="#FFFFFF",
            text_color="#000000",
            border_width=1,
            border_color="#800000"
        )

        self.summary_box.pack(
            fill="x",
            padx=30,
            pady=(5, 20)
        )

        self.update_summary()

    def update_summary(self):

        self.summary_box.configure(
            state="normal"
        )

        self.summary_box.delete(
            "1.0",
            tk.END
        )

        summary = get_preprocessing_summary(
            self.app.dataset,
            self.settings
        )

        text = (
            f"Numerical Columns: {summary['numeric_columns']}\n"
            f"Categorical Columns: {summary['categorical_columns']}\n"
            f"Remaining Missing Values: {summary['missing_values']}\n\n"

            "SELECTED PREPROCESSING SETTINGS\n"
            "----------------------------------------\n"
            f"Numeric Imputation: {summary['numeric_imputation']}\n"
            f"Categorical Imputation: {summary['categorical_imputation']}\n"
            f"Numeric Scaling: {summary['scaling']}\n"
            f"Categorical Encoding: {summary['encoding']}\n\n"

            "HOW PREPROCESSING WORKS\n"
            "----------------------------------------\n"
            "- Numeric missing values are handled using the selected "
            "imputation method.\n"

            "- Categorical missing values are filled using the selected "
            "method or removed when Drop Rows is selected.\n"

            "- Numeric scaling adjusts the scale of numerical predictors.\n"

            "- Categorical encoding converts categorical predictors into "
            "numerical representations.\n\n"

            "MODEL PREPROCESSING BEHAVIOR\n"
            "----------------------------------------\n"
            "- Regression and Classification fit preprocessing using "
            "training data only.\n"

            "- Clustering fits preprocessing using the selected dataset.\n"

            "- Drop Rows removes records with missing categorical predictor "
            "values when the model is executed.\n"

            "- These settings do not permanently modify your imported "
            "dataset.\n\n"

            "IMPORTANT:\n"
            "Changing these settings only configures how machine-learning "
            "models prepare their input data. To permanently change the "
            "dataset, use the available data-cleaning and feature-engineering "
            "functions."
        )

        self.summary_box.insert(
            tk.END,
            text
        )

        self.summary_box.configure(
            state="disabled"
        )

    # ==========================================
    # EXPORT PREPARED DATASET
    # ==========================================

    def create_export_section(self, parent):

        title = ctk.CTkLabel(
            parent,
            text="Export Prepared Dataset",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(10, 5)
        )

        frame = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000"
        )

        frame.pack(
            fill="x",
            padx=30,
            pady=(5, 30)
        )

        description = ctk.CTkLabel(
            frame,
            text=(
                "Save the current dataset, including changes made through "
                "data cleaning and feature engineering, as a separate CSV file. "
                "The original imported file will not be overwritten."
            ),
            font=("Arial", 13),
            text_color="#000000",
            justify="left",
            wraplength=850
        )

        description.pack(
            anchor="w",
            padx=15,
            pady=(15, 10)
        )

        export_button = ctk.CTkButton(
            frame,
            text="Export Dataset as CSV",
            command=self.export_dataset,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            height=40
        )

        export_button.pack(
            anchor="e",
            padx=15,
            pady=(5, 15)
        )

    def export_dataset(self):

        df = self.app.dataset

        if df is None or df.empty:

            messagebox.showwarning(
                "No Dataset",
                "There is no dataset available to export."
            )

            return

        if self.app.dataset_path:

            original_name = os.path.splitext(
                os.path.basename(self.app.dataset_path)
            )[0]

            default_name = f"{original_name}_prepared.csv"

        else:
            default_name = "prepared_dataset.csv"

        file_path = filedialog.asksaveasfilename(
            title="Export Prepared Dataset",
            defaultextension=".csv",
            initialfile=default_name,
            filetypes=[
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:

            df.to_csv(
                file_path,
                index=False,
                encoding="utf-8-sig"
            )

            self.app.preprocessing_history.append({
                "operation": "Dataset Export",
                "details": f"Prepared dataset exported to {file_path}."
            })

            messagebox.showinfo(
                "Export Successful",
                "The prepared dataset was exported successfully.\n\n"
                f"Saved to:\n{file_path}"
            )

        except (OSError, PermissionError) as error:

            messagebox.showerror(
                "Export Failed",
                "The dataset could not be saved. Check that the destination "
                "folder is accessible and the file is not open in another "
                f"application.\n\nDetails: {error}"
            )

        except Exception as error:

            messagebox.showerror(
                "Export Failed",
                "An unexpected error occurred while exporting the dataset.\n\n"
                f"Details: {error}"
            )

    # ==========================================
    # REFRESH PAGE
    # ==========================================

    def refresh_page(self):

        parent = self.master
        app = self.app

        self.destroy()

        DataPreparationPage(
            parent,
            app
        ).pack(
            fill="both",
            expand=True
        )