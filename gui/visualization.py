import customtkinter as ctk
import pandas as pd

from tkinter import messagebox, filedialog
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class VisualizationPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app = app
        self.df = self.app.dataset

        self.canvas = None
        self.figure = None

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

        if self.df is None or self.df.empty:
            self.show_no_dataset_message()
            return

        self.create_dataset_summary()
        self.create_chart_settings()
        self.create_chart_buttons()
        self.create_chart_area()

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def create_header(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Data Visualization",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 5))

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Create visual representations of your dataset.",
            font=("Arial", 13),
            text_color="#555555"
        ).pack(anchor="w", pady=(0, 20))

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
            justify="left"
        ).pack(anchor="w", pady=20)

    # --------------------------------------------------
    # DATASET SUMMARY
    # --------------------------------------------------

    def create_dataset_summary(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Dataset Overview",
            font=("Arial", 18, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 12))

        summary_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        summary_frame.pack(fill="x", pady=(0, 20))

        summary = [
            ("Total Rows", len(self.df)),
            ("Total Columns", len(self.df.columns)),
            (
                "Numeric Columns",
                len(self.df.select_dtypes(include="number").columns)
            ),
            (
                "Missing Values",
                int(self.df.isna().sum().sum())
            )
        ]

        for title, value in summary:

            card = ctk.CTkFrame(
                summary_frame,
                fg_color="#FFFFFF",
                border_width=1,
                border_color="#800000",
                corner_radius=8
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(0, 10)
            )

            ctk.CTkLabel(
                card,
                text=str(value),
                font=("Arial", 23, "bold"),
                text_color="#000000"
            ).pack(pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 11),
                text_color="#555555"
            ).pack(pady=(0, 15))

    # --------------------------------------------------
    # CHART SETTINGS
    # --------------------------------------------------

    def create_chart_settings(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Chart Configuration",
            font=("Arial", 18, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 12))

        settings_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        settings_frame.pack(fill="x", pady=(0, 15))

        # Chart type
        ctk.CTkLabel(
            settings_frame,
            text="Chart Type",
            font=("Arial", 12, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 5))

        self.chart_type = ctk.CTkOptionMenu(
            settings_frame,
            values=[
                "Histogram",
                "Bar Chart",
                "Scatter Plot",
                "Box Plot",
                "Line Chart",
                "Correlation Heatmap"
            ],
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF",
            command=self.on_chart_type_changed
        )

        self.chart_type.set("Histogram")

        self.chart_type.pack(
            anchor="w",
            pady=(0, 15)
        )

        # X axis
        ctk.CTkLabel(
            settings_frame,
            text="X-Axis / First Column",
            font=("Arial", 12, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 5))

        self.x_column = ctk.CTkOptionMenu(
            settings_frame,
            values=self.df.columns.tolist(),
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.x_column.pack(
            anchor="w",
            pady=(0, 15)
        )

        # Y axis
        ctk.CTkLabel(
            settings_frame,
            text="Y-Axis / Second Column",
            font=("Arial", 12, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 5))

        self.y_column = ctk.CTkOptionMenu(
            settings_frame,
            values=self.df.columns.tolist(),
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.y_column.pack(
            anchor="w",
            pady=(0, 15)
        )

        # Chart title
        ctk.CTkLabel(
            settings_frame,
            text="Chart Title",
            font=("Arial", 12, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 5))

        self.title_entry = ctk.CTkEntry(
            settings_frame,
            width=350,
            height=35,
            placeholder_text="Enter chart title",
            fg_color="#FFFFFF",
            text_color="#000000",
            border_color="#800000"
        )

        self.title_entry.pack(anchor="w")

    # --------------------------------------------------
    # CHART BUTTONS
    # --------------------------------------------------

    def create_chart_buttons(self):

        button_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            pady=(15, 20)
        )

        ctk.CTkButton(
            button_frame,
            text="Generate Chart",
            command=self.generate_chart,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            height=40,
            width=160
        ).pack(side="left", padx=(0, 10))

        self.save_button = ctk.CTkButton(
            button_frame,
            text="Save Chart",
            command=self.save_chart,
            fg_color="#FFFFFF",
            hover_color="#FBFB73",
            text_color="#000000",
            border_width=1,
            border_color="#800000",
            height=40,
            width=130,
            state="disabled"
        )

        self.save_button.pack(side="left")

    # --------------------------------------------------
    # CHART AREA
    # --------------------------------------------------

    def create_chart_area(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Visualization Preview",
            font=("Arial", 18, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 10))

        self.chart_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="#FFFFFF"
        )

        self.chart_frame.pack(
            fill="both",
            expand=True,
            pady=(0, 25)
        )

        self.chart_placeholder = ctk.CTkLabel(
            self.chart_frame,
            text="Your generated chart will appear here.",
            font=("Arial", 13),
            text_color="#555555"
        )

        self.chart_placeholder.pack(
            pady=50
        )

    # --------------------------------------------------
    # CHART TYPE CHANGED
    # --------------------------------------------------

    def on_chart_type_changed(self, selected_type):

        if selected_type == "Correlation Heatmap":

            self.x_column.configure(state="disabled")
            self.y_column.configure(state="disabled")

        else:

            self.x_column.configure(state="normal")

            if selected_type in ["Histogram", "Bar Chart", "Box Plot"]:
                self.y_column.configure(state="disabled")
            else:
                self.y_column.configure(state="normal")

    # --------------------------------------------------
    # GENERATE CHART
    # --------------------------------------------------

    def generate_chart(self):

        chart_type = self.chart_type.get()

        x_column = self.x_column.get()
        y_column = self.y_column.get()

        chart_title = self.title_entry.get().strip()

        if not chart_title:
            chart_title = chart_type

        try:

            if chart_type != "Correlation Heatmap":

                if x_column not in self.df.columns:
                    raise ValueError("Please select a valid X-axis column.")

            if chart_type in ["Scatter Plot", "Line Chart"]:

                if y_column not in self.df.columns:
                    raise ValueError("Please select a valid Y-axis column.")

                if x_column == y_column:
                    raise ValueError("Please select two different columns.")

            self.clear_chart()

            self.figure = Figure(
                figsize=(9, 5),
                dpi=100
            )

            axis = self.figure.add_subplot(111)

            if chart_type == "Histogram":

                self.create_histogram(
                    axis,
                    x_column,
                    chart_title
                )

            elif chart_type == "Bar Chart":

                self.create_bar_chart(
                    axis,
                    x_column,
                    chart_title
                )

            elif chart_type == "Scatter Plot":

                self.create_scatter_plot(
                    axis,
                    x_column,
                    y_column,
                    chart_title
                )

            elif chart_type == "Box Plot":

                self.create_box_plot(
                    axis,
                    x_column,
                    chart_title
                )

            elif chart_type == "Line Chart":

                self.create_line_chart(
                    axis,
                    x_column,
                    y_column,
                    chart_title
                )

            elif chart_type == "Correlation Heatmap":

                self.create_correlation_heatmap(
                    axis,
                    chart_title
                )

            self.figure.tight_layout()

            self.canvas = FigureCanvasTkAgg(
                self.figure,
                master=self.chart_frame
            )

            self.canvas.draw()

            self.canvas.get_tk_widget().pack(
                fill="both",
                expand=True,
                pady=10
            )

            self.save_button.configure(state="normal")

        except Exception as error:

            self.clear_chart()

            messagebox.showerror(
                "Visualization Error",
                str(error)
            )

    # --------------------------------------------------
    # HISTOGRAM
    # --------------------------------------------------

    def create_histogram(self, axis, column, title):

        if not pd.api.types.is_numeric_dtype(self.df[column]):
            raise ValueError(
                "Histogram requires a numeric column."
            )

        values = self.df[column].dropna()

        if values.empty:
            raise ValueError("The selected column contains no usable values.")

        axis.hist(
            values,
            bins=15,
            color="#800000",
            edgecolor="#800000"
        )

        axis.set_xlabel(column)
        axis.set_ylabel("Frequency")
        axis.set_title(title)

    # --------------------------------------------------
    # BAR CHART
    # --------------------------------------------------

    def create_bar_chart(self, axis, column, title):

        values = self.df[column].dropna()

        if values.empty:
            raise ValueError("The selected column contains no usable values.")

        counts = values.astype(str).value_counts().head(20)

        axis.bar(
            counts.index,
            counts.values,
            color="#800000",
            edgecolor="#800000"
        )

        axis.set_xlabel(column)
        axis.set_ylabel("Frequency")
        axis.set_title(title)

        axis.tick_params(
            axis="x",
            labelrotation=45
        )

    # --------------------------------------------------
    # SCATTER PLOT
    # --------------------------------------------------

    def create_scatter_plot(self, axis, x_column, y_column, title):

        if not pd.api.types.is_numeric_dtype(self.df[x_column]):
            raise ValueError("The X-axis column must be numeric.")

        if not pd.api.types.is_numeric_dtype(self.df[y_column]):
            raise ValueError("The Y-axis column must be numeric.")

        data = self.df[[x_column, y_column]].dropna()

        if data.empty:
            raise ValueError("There are no usable records to plot.")

        axis.scatter(
            data[x_column],
            data[y_column],
            color="#800000",
            alpha=0.6
        )

        axis.set_xlabel(x_column)
        axis.set_ylabel(y_column)
        axis.set_title(title)

    # --------------------------------------------------
    # BOX PLOT
    # --------------------------------------------------

    def create_box_plot(self, axis, column, title):

        if not pd.api.types.is_numeric_dtype(self.df[column]):
            raise ValueError("Box Plot requires a numeric column.")

        values = self.df[column].dropna()

        if values.empty:
            raise ValueError("The selected column contains no usable values.")

        axis.boxplot(
            values,
            patch_artist=True,
            boxprops={"facecolor": "#FBFB73"}
        )

        axis.set_ylabel(column)
        axis.set_title(title)

    # --------------------------------------------------
    # LINE CHART
    # --------------------------------------------------

    def create_line_chart(self, axis, x_column, y_column, title):

        if not pd.api.types.is_numeric_dtype(self.df[x_column]):
            raise ValueError("The X-axis column must be numeric.")

        if not pd.api.types.is_numeric_dtype(self.df[y_column]):
            raise ValueError("The Y-axis column must be numeric.")

        data = self.df[[x_column, y_column]].dropna()

        if data.empty:
            raise ValueError("There are no usable records to plot.")

        data = data.sort_values(by=x_column)

        axis.plot(
            data[x_column],
            data[y_column],
            color="#800000",
            marker="o",
            markersize=3
        )

        axis.set_xlabel(x_column)
        axis.set_ylabel(y_column)
        axis.set_title(title)

    # --------------------------------------------------
    # CORRELATION HEATMAP
    # --------------------------------------------------

    def create_correlation_heatmap(self, axis, title):

        numeric_data = self.df.select_dtypes(
            include="number"
        )

        if numeric_data.shape[1] < 2:
            raise ValueError(
                "Correlation Heatmap requires at least two numeric columns."
            )

        correlation = numeric_data.corr()

        if correlation.isna().all().all():
            raise ValueError(
                "A correlation heatmap cannot be generated "
                "from the selected numeric data."
            )

        image = axis.imshow(
            correlation,
            cmap="Greys",
            vmin=-1,
            vmax=1
        )

        axis.set_xticks(range(len(correlation.columns)))
        axis.set_yticks(range(len(correlation.columns)))

        axis.set_xticklabels(
            correlation.columns,
            rotation=45,
            ha="right"
        )

        axis.set_yticklabels(correlation.columns)

        for row in range(len(correlation.columns)):

            for column in range(len(correlation.columns)):

                value = correlation.iloc[row, column]

                if pd.notna(value):

                    axis.text(
                        column,
                        row,
                        f"{value:.2f}",
                        ha="center",
                        va="center",
                        fontsize=8
                    )

        axis.set_title(title)

        self.figure.colorbar(
            image,
            ax=axis,
            label="Correlation"
        )

    # --------------------------------------------------
    # CLEAR CHART
    # --------------------------------------------------

    def clear_chart(self):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        self.canvas = None

        self.save_button.configure(state="disabled")

    # --------------------------------------------------
    # SAVE CHART
    # --------------------------------------------------

    def save_chart(self):

        if self.figure is None:
            messagebox.showwarning(
                "Save Chart",
                "Please generate a chart first."
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg"),
                ("PDF Document", "*.pdf")
            ],
            title="Save Visualization"
        )

        if not file_path:
            return

        try:

            self.figure.savefig(
                file_path,
                dpi=300,
                bbox_inches="tight"
            )

            messagebox.showinfo(
                "Chart Saved",
                f"Your chart was successfully saved:\n{file_path}"
            )

        except Exception as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )