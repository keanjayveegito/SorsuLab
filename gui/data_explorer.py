import customtkinter as ctk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class DataExplorerPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(
            parent,
            fg_color="#FFFFFF",
            corner_radius=0
        )

        self.app = app
        self.df = self.app.dataset

        self.pack(
            fill="both",
            expand=True
        )

        self.create_interface()

    def create_interface(self):

        # Main scrollable container
        self.scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#FFFFFF"
        )

        self.scrollable_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # Header
        header = ctk.CTkLabel(
            self.scrollable_frame,
            text="Data Explorer",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        )

        header.pack(
            anchor="w",
            pady=(5, 5)
        )

        description = ctk.CTkLabel(
            self.scrollable_frame,
            text=(
                "Explore your dataset, inspect columns, and create "
                "basic exploratory visualizations."
            ),
            font=("Arial", 14),
            text_color="#000000"
        )

        description.pack(
            anchor="w",
            pady=(0, 20)
        )

        # Check whether a dataset is available
        if self.df is None:

            self.show_no_dataset_message()

            return

        # Dataset overview
        self.create_overview()

        # Dataset preview
        self.create_preview()

        # Column information
        self.create_column_information()

        # Visualization section
        self.create_visualization_section()

    # ---------------------------------------------------------
    # NO DATASET MESSAGE
    # ---------------------------------------------------------

    def show_no_dataset_message(self):

        message = ctk.CTkLabel(
            self.scrollable_frame,
            text=(
                "No dataset is currently loaded.\n\n"
                "Please go to Import Dataset and select a CSV file."
            ),
            font=("Arial", 18),
            text_color="#000000",
            justify="center"
        )

        message.pack(
            fill="x",
            pady=40,
            padx=30
        )

    # ---------------------------------------------------------
    # DATASET OVERVIEW
    # ---------------------------------------------------------

    def create_overview(self):

        title = ctk.CTkLabel(
            self.scrollable_frame,
            text="Dataset Overview",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            pady=(5, 10)
        )

        overview_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="#FFFFFF"
        )

        overview_frame.pack(
            fill="x",
            pady=(0, 25)
        )

        rows = len(self.df)
        columns = len(self.df.columns)
        missing = int(self.df.isna().sum().sum())
        duplicates = int(self.df.duplicated().sum())

        statistics = [
            ("Total Rows", rows),
            ("Total Columns", columns),
            ("Missing Values", missing),
            ("Duplicate Rows", duplicates)
        ]

        for index, (label, value) in enumerate(statistics):

            card = ctk.CTkFrame(
                overview_frame,
                fg_color="#F5F5F5",
                corner_radius=8,
                border_width=1,
                border_color="#800000"
            )

            card.grid(
                row=0,
                column=index,
                padx=5,
                sticky="nsew"
            )

            overview_frame.grid_columnconfigure(
                index,
                weight=1
            )

            value_label = ctk.CTkLabel(
                card,
                text=str(value),
                font=("Arial", 24, "bold"),
                text_color="#000000"
            )

            value_label.pack(
                pady=(15, 2)
            )

            name_label = ctk.CTkLabel(
                card,
                text=label,
                font=("Arial", 12),
                text_color="#000000"
            )

            name_label.pack(
                pady=(0, 15)
            )

    # ---------------------------------------------------------
    # DATA PREVIEW
    # ---------------------------------------------------------

    def create_preview(self):

        title = ctk.CTkLabel(
            self.scrollable_frame,
            text="Data Preview",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            pady=(5, 10)
        )

        description = ctk.CTkLabel(
            self.scrollable_frame,
            text="Showing the first 100 rows of the current dataset.",
            font=("Arial", 13),
            text_color="#000000"
        )

        description.pack(
            anchor="w",
            pady=(0, 10)
        )

        table_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000",
            corner_radius=5
        )

        table_frame.pack(
            fill="x",
            pady=(0, 25)
        )

        # Horizontal scrollbar
        horizontal_scrollbar = ctk.CTkScrollbar(
            table_frame,
            orientation="horizontal"
        )

        horizontal_scrollbar.pack(
            side="bottom",
            fill="x"
        )

        # Vertical scrollbar
        vertical_scrollbar = ctk.CTkScrollbar(
            table_frame,
            orientation="vertical"
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        # Table
        import tkinter.ttk as ttk

        tree = ttk.Treeview(
            table_frame,
            columns=list(self.df.columns),
            show="headings",
            height=10,
            xscrollcommand=horizontal_scrollbar.set,
            yscrollcommand=vertical_scrollbar.set
        )

        horizontal_scrollbar.configure(
            command=tree.xview
        )

        vertical_scrollbar.configure(
            command=tree.yview
        )

        for column in self.df.columns:

            tree.heading(
                column,
                text=str(column)
            )

            tree.column(
                column,
                width=140,
                minwidth=100,
                anchor="center"
            )

        preview_df = self.df.head(100)

        for _, row in preview_df.iterrows():

            values = []

            for value in row:

                if pd.isna(value):
                    values.append("")

                else:
                    values.append(str(value))

            tree.insert(
                "",
                "end",
                values=values
            )

        tree.pack(
            fill="both",
            expand=True
        )

    # ---------------------------------------------------------
    # COLUMN INFORMATION
    # ---------------------------------------------------------

    def create_column_information(self):

        title = ctk.CTkLabel(
            self.scrollable_frame,
            text="Column Information",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            pady=(5, 10)
        )

        table_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000",
            corner_radius=5
        )

        table_frame.pack(
            fill="x",
            pady=(0, 25)
        )

        import tkinter.ttk as ttk

        columns = [
            "Column",
            "Data Type",
            "Missing Values",
            "Unique Values"
        ]

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=min(len(self.df.columns), 10)
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

            tree.column(
                column,
                width=180,
                anchor="center"
            )

        for column in self.df.columns:

            dtype = str(self.df[column].dtype)
            missing = int(self.df[column].isna().sum())
            unique = int(self.df[column].nunique(dropna=True))

            tree.insert(
                "",
                "end",
                values=(
                    str(column),
                    dtype,
                    missing,
                    unique
                )
            )

        tree.pack(
            fill="x",
            padx=5,
            pady=5
        )

    # ---------------------------------------------------------
    # VISUALIZATION SECTION
    # ---------------------------------------------------------

    def create_visualization_section(self):

        title = ctk.CTkLabel(
            self.scrollable_frame,
            text="Exploratory Visualization",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        title.pack(
            anchor="w",
            pady=(5, 10)
        )

        description = ctk.CTkLabel(
            self.scrollable_frame,
            text=(
                "Select a chart type and the required columns, "
                "then click Generate Chart."
            ),
            font=("Arial", 13),
            text_color="#000000"
        )

        description.pack(
            anchor="w",
            pady=(0, 15)
        )

        # Chart controls
        control_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent",
            corner_radius=0
        )

        control_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        # Chart type
        chart_label = ctk.CTkLabel(
            control_frame,
            text="Chart Type",
            font=("Arial", 13, "bold"),
            text_color="#000000"
        )

        chart_label.grid(
            row=0,
            column=0,
            padx=(0, 15),
            pady=(0, 5),
            sticky="w"
        )

        self.chart_type = ctk.CTkComboBox(
            control_frame,
            values=[
                "Histogram",
                "Bar Chart",
                "Scatter Plot",
                "Box Plot"
            ],
            width=200,
            fg_color="#FFFFFF",
            text_color="#000000",
            border_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000"
        )

        self.chart_type.grid(
            row=1,
            column=0,
            padx=(0, 15),
            sticky="w"
        )

        self.chart_type.set("Histogram")

        # X-axis
        x_label = ctk.CTkLabel(
            control_frame,
            text="X-Axis / Column",
            font=("Arial", 13, "bold"),
            text_color="#000000"
        )

        x_label.grid(
            row=0,
            column=1,
            padx=15,
            pady=(0, 5),
            sticky="w"
        )

        self.x_column = ctk.CTkComboBox(
            control_frame,
            values=list(self.df.columns),
            width=200,
            fg_color="#FFFFFF",
            text_color="#000000",
            border_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000"
        )

        self.x_column.grid(
            row=1,
            column=1,
            padx=15,
            sticky="w"
        )

        if len(self.df.columns) > 0:
            self.x_column.set(str(self.df.columns[0]))

        # Y-axis
        y_label = ctk.CTkLabel(
            control_frame,
            text="Y-Axis / Column",
            font=("Arial", 13, "bold"),
            text_color="#000000"
        )

        y_label.grid(
            row=0,
            column=2,
            padx=15,
            pady=(0, 5),
            sticky="w"
        )

        self.y_column = ctk.CTkComboBox(
            control_frame,
            values=list(self.df.columns),
            width=200,
            fg_color="#FFFFFF",
            text_color="#000000",
            border_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000"
        )

        self.y_column.grid(
            row=1,
            column=2,
            padx=15,
            sticky="w"
        )

        if len(self.df.columns) > 1:
            self.y_column.set(str(self.df.columns[1]))
        elif len(self.df.columns) > 0:
            self.y_column.set(str(self.df.columns[0]))

        # Generate button
        generate_button = ctk.CTkButton(
            control_frame,
            text="Generate Chart",
            width=180,
            height=40,
            corner_radius=5,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            font=("Arial", 13, "bold"),
            command=self.generate_chart
        )

        generate_button.grid(
            row=1,
            column=3,
            padx=(15, 0),
            sticky="w"
        )

        # Chart output
        self.chart_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent",
            corner_radius=0
        )

        self.chart_frame.pack(
            fill="both",
            expand=True,
            pady=(0, 30)
        )

    # ---------------------------------------------------------
    # GENERATE CHART
    # ---------------------------------------------------------

    def generate_chart(self):

        chart_type = self.chart_type.get()
        x_column = self.x_column.get()
        y_column = self.y_column.get()

        # Remove previous chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        if x_column not in self.df.columns:

            self.show_chart_error(
                "Please select a valid X-axis column."
            )

            return

        if y_column not in self.df.columns:

            self.show_chart_error(
                "Please select a valid Y-axis column."
            )

            return

        try:

            figure, axis = plt.subplots(
                figsize=(9, 5)
            )

            if chart_type == "Histogram":

                if not pd.api.types.is_numeric_dtype(
                    self.df[x_column]
                ):

                    raise ValueError(
                        "Histogram requires a numeric column."
                    )

                values = self.df[x_column].dropna()

                axis.hist(values)

                axis.set_xlabel(x_column)
                axis.set_ylabel("Frequency")
                axis.set_title(
                    f"Distribution of {x_column}"
                )

            elif chart_type == "Bar Chart":

                values = self.df[x_column].value_counts()

                values = values.head(20)

                axis.bar(
                    values.index.astype(str),
                    values.values
                )

                axis.set_xlabel(x_column)
                axis.set_ylabel("Count")
                axis.set_title(
                    f"Frequency of {x_column}"
                )

                axis.tick_params(
                    axis="x",
                    rotation=45
                )

            elif chart_type == "Scatter Plot":

                if not pd.api.types.is_numeric_dtype(
                    self.df[x_column]
                ):

                    raise ValueError(
                        "Scatter Plot requires a numeric X-axis column."
                    )

                if not pd.api.types.is_numeric_dtype(
                    self.df[y_column]
                ):

                    raise ValueError(
                        "Scatter Plot requires a numeric Y-axis column."
                    )

                clean_data = self.df[
                    [x_column, y_column]
                ].dropna()

                axis.scatter(
                    clean_data[x_column],
                    clean_data[y_column]
                )

                axis.set_xlabel(x_column)
                axis.set_ylabel(y_column)
                axis.set_title(
                    f"{y_column} vs {x_column}"
                )

            elif chart_type == "Box Plot":

                if not pd.api.types.is_numeric_dtype(
                    self.df[x_column]
                ):

                    raise ValueError(
                        "Box Plot requires a numeric column."
                    )

                values = self.df[x_column].dropna()

                axis.boxplot(values)

                axis.set_ylabel(x_column)
                axis.set_title(
                    f"Box Plot of {x_column}"
                )

            else:

                raise ValueError(
                    "Invalid chart type."
                )

            figure.tight_layout()

            canvas = FigureCanvasTkAgg(
                figure,
                master=self.chart_frame
            )

            canvas.draw()

            canvas.get_tk_widget().pack(
                fill="both",
                expand=True
            )

            plt.close(figure)

        except ValueError as error:

            plt.close("all")

            self.show_chart_error(
                str(error)
            )

        except Exception as error:

            plt.close("all")

            self.show_chart_error(
                f"Unable to generate chart: {error}"
            )

    # ---------------------------------------------------------
    # CHART ERROR
    # ---------------------------------------------------------

    def show_chart_error(self, message):

        error_label = ctk.CTkLabel(
            self.chart_frame,
            text=message,
            font=("Arial", 14, "bold"),
            text_color="#000000"
        )

        error_label.pack(
            pady=30
        )