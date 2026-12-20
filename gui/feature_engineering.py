import customtkinter as ctk
from tkinter import messagebox

from core.feature_engineering import (
    create_derived_feature,
    extract_date_component
)


class FeatureEngineeringPage(ctk.CTkFrame):

    def __init__(self, parent, app):

        super().__init__(
            parent,
            fg_color="#FFFFFF",
            corner_radius=0
        )

        self.app = app
        self.dataset = self.app.dataset

        self.create_interface()

    # =====================================
    # MAIN INTERFACE
    # =====================================

    def create_interface(self):

        self.scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=0
        )

        self.scrollable_frame.pack(
            fill="both",
            expand=True
        )

        parent = self.scrollable_frame

        ctk.CTkLabel(
            parent,
            text="Feature Engineering",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=30,
            pady=(25, 5)
        )

        ctk.CTkLabel(
            parent,
            text="Create new features using existing dataset columns.",
            font=("Arial", 13),
            text_color="#555555"
        ).pack(
            anchor="w",
            padx=30,
            pady=(0, 20)
        )

        if self.dataset is None:

            ctk.CTkLabel(
                parent,
                text="No dataset imported yet.\n\n"
                     "Please import a CSV dataset first.",
                font=("Arial", 18),
                text_color="#000000"
            ).pack(pady=40)

            return

        self.create_dataset_information(parent)
        self.create_derived_feature_section(parent)
        self.create_date_feature_section(parent)

    # =====================================
    # DATASET INFORMATION
    # =====================================

    def create_dataset_information(self, parent):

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

        ctk.CTkLabel(
            frame,
            text=(
                f"Dataset Rows: {len(self.dataset)}\n"
                f"Dataset Columns: {len(self.dataset.columns)}"
            ),
            font=("Arial", 14),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

    # =====================================
    # DERIVED FEATURE SECTION
    # =====================================

    def create_derived_feature_section(self, parent):

        section = ctk.CTkFrame(
            parent,
            fg_color="#F5F5F5",
            corner_radius=10
        )

        section.pack(
            fill="x",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            section,
            text="Create Derived Feature",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 10)
        )

        numeric_columns = self.dataset.select_dtypes(
            include=["number"]
        ).columns.tolist()

        if len(numeric_columns) < 2:

            ctk.CTkLabel(
                section,
                text="At least two numeric columns are required.",
                text_color="#000000"
            ).pack(padx=20, pady=15)

            return

        self.first_column = ctk.StringVar(
            value=numeric_columns[0]
        )

        self.second_column = ctk.StringVar(
            value=numeric_columns[1]
        )

        self.operation = ctk.StringVar(
            value="Addition"
        )

        self.new_feature_name = ctk.StringVar()

        self.create_dropdown(
            section,
            "First Column",
            self.first_column,
            numeric_columns
        )

        self.create_dropdown(
            section,
            "Operation",
            self.operation,
            [
                "Addition",
                "Subtraction",
                "Multiplication",
                "Division"
            ]
        )

        self.create_dropdown(
            section,
            "Second Column",
            self.second_column,
            numeric_columns
        )

        self.create_entry(
            section,
            "New Feature Name",
            self.new_feature_name
        )

        ctk.CTkButton(
            section,
            text="Create Feature",
            command=self.create_feature,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            height=40
        ).pack(
            anchor="e",
            padx=20,
            pady=20
        )

    # =====================================
    # DATE FEATURE SECTION
    # =====================================

    def create_date_feature_section(self, parent):

        section = ctk.CTkFrame(
            parent,
            fg_color="#F5F5F5",
            corner_radius=10
        )

        section.pack(
            fill="x",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            section,
            text="Extract Date Components",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 10)
        )

        columns = self.dataset.columns.tolist()

        self.date_column = ctk.StringVar(
            value=columns[0]
        )

        self.date_component = ctk.StringVar(
            value="Year"
        )

        self.date_feature_name = ctk.StringVar()

        self.create_dropdown(
            section,
            "Date Column",
            self.date_column,
            columns
        )

        self.create_dropdown(
            section,
            "Date Component",
            self.date_component,
            ["Year", "Month", "Day"]
        )

        self.create_entry(
            section,
            "New Feature Name",
            self.date_feature_name
        )

        ctk.CTkButton(
            section,
            text="Extract Feature",
            command=self.extract_feature,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            height=40
        ).pack(
            anchor="e",
            padx=20,
            pady=20
        )

    # =====================================
    # REUSABLE DROPDOWN
    # =====================================

    def create_dropdown(
        self,
        parent,
        label,
        variable,
        values
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=20,
            pady=8
        )

        ctk.CTkLabel(
            frame,
            text=label,
            text_color="#000000",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            pady=5
        )

        ctk.CTkOptionMenu(
            frame,
            variable=variable,
            values=values,
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF",
            dropdown_fg_color="#FFFFFF",
            dropdown_text_color="#000000"
        ).pack(
            fill="x"
        )

    # =====================================
    # REUSABLE ENTRY
    # =====================================

    def create_entry(
        self,
        parent,
        label,
        variable
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=20,
            pady=8
        )

        ctk.CTkLabel(
            frame,
            text=label,
            text_color="#000000",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            pady=5
        )

        ctk.CTkEntry(
            frame,
            textvariable=variable,
            fg_color="#FFFFFF",
            text_color="#000000",
            border_color="#800000"
        ).pack(
            fill="x"
        )

    # =====================================
    # CREATE DERIVED FEATURE
    # =====================================

    def create_feature(self):

        name = self.new_feature_name.get().strip()

        try:

            updated_dataset = create_derived_feature(
                self.app.dataset,
                self.first_column.get(),
                self.second_column.get(),
                self.operation.get(),
                name
            )

            self.app.dataset = updated_dataset

            self.app.feature_engineering_history.append({
                "operation": "Derived Feature",
                "details": f"Created {name}."
            })

            messagebox.showinfo(
                "Success",
                f"Feature '{name}' was created successfully."
            )

            self.refresh_page()

        except (ValueError, TypeError, ZeroDivisionError) as error:

            messagebox.showerror(
                "Feature Engineering Error",
                str(error)
            )

    # =====================================
    # EXTRACT DATE FEATURE
    # =====================================

    def extract_feature(self):

        name = self.date_feature_name.get().strip()

        try:

            updated_dataset = extract_date_component(
                self.app.dataset,
                self.date_column.get(),
                self.date_component.get(),
                name
            )

            self.app.dataset = updated_dataset

            self.app.feature_engineering_history.append({
                "operation": "Date Extraction",
                "details": f"Created {name}."
            })

            messagebox.showinfo(
                "Success",
                f"Date feature '{name}' was created successfully."
            )

            self.refresh_page()

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Feature Engineering Error",
                str(error)
            )

    # =====================================
    # REFRESH PAGE
    # =====================================

    def refresh_page(self):

        parent = self.master
        app = self.app

        self.destroy()

        FeatureEngineeringPage(
            parent,
            app
        ).pack(
            fill="both",
            expand=True
        )