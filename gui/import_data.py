import customtkinter as ctk
import pandas as pd
import tkinter as tk

from tkinter import filedialog, ttk, messagebox

from core.data_loader import (
    load_dataset,
    get_dataset_information
)


class ImportDatasetPage(ctk.CTkFrame):

    def __init__(self, parent, app):

        super().__init__(
            parent,
            fg_color="#FFFFFF"
        )

        self.app = app
        self.df = None

        self.create_interface()

    def create_interface(self):

        # Main title
        header = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF"
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(25, 10)
        )

        title = ctk.CTkLabel(
            header,
            text="Import Dataset",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        )

        title.pack(anchor="w")

        description = ctk.CTkLabel(
            header,
            text="Import and inspect your CSV dataset.",
            font=("Arial", 13),
            text_color="#555555"
        )

        description.pack(anchor="w", pady=5)

        # Import section
        import_frame = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000"
        )

        import_frame.pack(
            fill="x",
            padx=30,
            pady=15
        )

        self.file_label = ctk.CTkLabel(
            import_frame,
            text="No dataset selected",
            font=("Arial", 13),
            text_color="#000000"
        )

        self.file_label.pack(
            side="left",
            padx=20,
            pady=20
        )

        browse_button = ctk.CTkButton(
            import_frame,
            text="Browse CSV",
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            command=self.browse_file
        )

        browse_button.pack(
            side="right",
            padx=20,
            pady=15
        )

        # Statistics section
        self.stats_frame = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF"
        )

        self.stats_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.stat_labels = {}

        statistics = [
            ("Total Rows", "rows"),
            ("Total Columns", "columns"),
            ("Missing Values", "missing"),
            ("Duplicate Rows", "duplicates")
        ]

        for title, key in statistics:

            card = ctk.CTkFrame(
                self.stats_frame,
                fg_color="#FFFFFF",
                border_width=1,
                border_color="#800000"
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5
            )

            label = ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 12),
                text_color="#000000"
            )

            label.pack(pady=(15, 5))

            value = ctk.CTkLabel(
                card,
                text="0",
                font=("Arial", 24, "bold"),
                text_color="#000000"
            )

            value.pack(pady=(5, 15))

            self.stat_labels[key] = value

        # Dataset preview
        preview_title = ctk.CTkLabel(
            self,
            text="Dataset Preview",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        preview_title.pack(
            anchor="w",
            padx=30,
            pady=(20, 5)
        )

        table_frame = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        # Table styling
        style = ttk.Style()

        style.configure(
            "Treeview",
            font=("Arial", 10),
            rowheight=28
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        # Dataset table
        self.table = ttk.Treeview(
            table_frame,
            show="headings"
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Scrollbars
        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        vertical_scroll.pack(side="right", fill="y")

        horizontal_scroll = ttk.Scrollbar(
            self,
            orient="horizontal",
            command=self.table.xview
        )

        horizontal_scroll.pack(
            fill="x",
            padx=30
        )

        self.table.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        # Column information
        info_title = ctk.CTkLabel(
            self,
            text="Column Information",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        )

        info_title.pack(
            anchor="w",
            padx=30,
            pady=(15, 5)
        )

        self.info_box = ctk.CTkTextbox(
            self,
            height=150,
            fg_color="#FFFFFF",
            text_color="#000000",
            border_width=1,
            border_color="#800000",
            font=("Consolas", 12)
        )

        self.info_box.pack(
            fill="x",
            padx=30,
            pady=(5, 20)
        )

        self.info_box.configure(state="disabled")

    def browse_file(self):

        file_path = filedialog.askopenfilename(
            title="Select Dataset",
            filetypes=[
                ("CSV Files", "*.csv"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        try:

            df = load_dataset(file_path)

            information = get_dataset_information(df)

            # Save dataset
            self.df = df

            self.app.dataset = df
            self.app.dataset_path = file_path

            # Update filename
            self.file_label.configure(
                text=file_path.split("/")[-1].split("\\")[-1]
            )

            # Update statistics
            self.update_statistics(information)

            # Update preview
            self.update_table(df)

            # Update column information
            self.update_column_information(information)

            messagebox.showinfo(
                "Success",
                "Dataset imported successfully!"
            )

        except (ValueError, UnicodeError, OSError, pd.errors.ParserError) as error:

            messagebox.showerror(
                "Import Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Unexpected Error",
                f"Unable to import dataset:\n{error}"
            )

    def update_statistics(self, information):

        self.stat_labels["rows"].configure(
            text=str(information["rows"])
        )

        self.stat_labels["columns"].configure(
            text=str(information["columns"])
        )

        self.stat_labels["missing"].configure(
            text=str(information["missing_values"])
        )

        self.stat_labels["duplicates"].configure(
            text=str(information["duplicate_rows"])
        )

    def update_table(self, df):

        # Remove previous data
        self.table.delete(*self.table.get_children())

        columns = [str(column) for column in df.columns]

        self.table["columns"] = columns

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=150,
                minwidth=100,
                anchor="center"
            )

        # Display first 100 records
        preview = df.head(100)

        for _, row in preview.iterrows():

            values = [
                "Missing" if pd.isna(value) else str(value)
                for value in row
            ]

            self.table.insert(
                "",
                "end",
                values=values
            )

    def update_column_information(self, information):

        self.info_box.configure(state="normal")

        self.info_box.delete("1.0", tk.END)

        for column in information["column_information"]:

            text = (
                f"Column: {column['name']}\n"
                f"Data Type: {column['data_type']}\n"
                f"Missing Values: {column['missing']}\n"
                f"Unique Values: {column['unique']}\n"
                f"{'-' * 45}\n"
            )

            self.info_box.insert(
                tk.END,
                text
            )

        self.info_box.configure(state="disabled")