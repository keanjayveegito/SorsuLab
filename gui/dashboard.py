import os
import customtkinter as ctk
from PIL import Image


class DashboardPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app = app

        self.pack(fill="both", expand=True)

        self.sorsu_logo = None
        self.cict_logo = None

        self.create_header()
        self.create_statistics()
        self.create_welcome_section()

        self.update_statistics()

    # --------------------------------------------------
    # LOAD LOGO
    # --------------------------------------------------

    def load_logo(self, logo_path, max_size=(60, 60)):

        if not os.path.exists(logo_path):
            print(f"Logo not found: {logo_path}")
            return None

        try:
            image = Image.open(logo_path).convert("RGBA")

            image.thumbnail(
                max_size,
                Image.Resampling.LANCZOS
            )

            return ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=image.size
            )

        except Exception as error:
            print(f"Unable to load logo: {error}")
            return None

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF"
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(25, 10)
        )

        # TITLE SECTION

        title_section = ctk.CTkFrame(
            header,
            fg_color="#FFFFFF"
        )

        title_section.pack(
            side="left",
            fill="y"
        )

        ctk.CTkLabel(
            title_section,
            text="Dashboard",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_section,
            text="Data Science and Machine Learning Platform",
            font=("Arial", 13),
            text_color="#000000"
        ).pack(anchor="w", pady=(3, 0))

        # LOGO SECTION

        logo_section = ctk.CTkFrame(
            header,
            fg_color="#FFFFFF"
        )

        logo_section.pack(
            side="right",
            padx=5
        )

        sorsu_path = self.app.sorsu_logo_path
        cict_path = self.app.cict_logo_path

        self.sorsu_logo = self.load_logo(
            sorsu_path,
            (60, 60)
        )

        self.cict_logo = self.load_logo(
            cict_path,
            (60, 60)
        )

        if self.sorsu_logo:

            ctk.CTkLabel(
                logo_section,
                text="",
                image=self.sorsu_logo
            ).pack(
                side="left",
                padx=8
            )

        if self.cict_logo:

            ctk.CTkLabel(
                logo_section,
                text="",
                image=self.cict_logo
            ).pack(
                side="left",
                padx=8
            )

    # --------------------------------------------------
    # STATISTICS
    # --------------------------------------------------

    def create_statistics(self):

        stats_frame = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF"
        )

        stats_frame.pack(
            fill="x",
            padx=30,
            pady=20
        )

        self.statistic_labels = {}

        statistics = [
            ("Total Rows", "total_rows"),
            ("Total Columns", "total_columns"),
            ("Missing Values", "missing_values"),
            ("Duplicate Rows", "duplicate_rows")
        ]

        for title, key in statistics:

            card = ctk.CTkFrame(
                stats_frame,
                fg_color="#FFFFFF",
                border_width=1,
                border_color="#800000",
                corner_radius=8
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=8,
                pady=5
            )

            label = ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 13),
                text_color="#000000"
            )

            label.pack(pady=(20, 5))

            number = ctk.CTkLabel(
                card,
                text="0",
                font=("Arial", 30, "bold"),
                text_color="#000000"
            )

            number.pack(pady=(5, 20))

            self.statistic_labels[key] = number

    # --------------------------------------------------
    # WELCOME SECTION
    # --------------------------------------------------

    def create_welcome_section(self):

        section = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#800000",
            corner_radius=8
        )

        section.pack(
            fill="both",
            expand=True,
            padx=38,
            pady=20
        )

        title = ctk.CTkLabel(
            section,
            text="Welcome to SorSU DataLab",
            font=("Arial", 24, "bold"),
            text_color="#000000"
        )

        title.pack(pady=(40, 15))

        description = ctk.CTkLabel(
            section,
            text=(
                "Explore your datasets, prepare your data, "
                "and perform machine learning analysis.\n\n"
                "Import a dataset to get started with "
                "your data science workflow."
            ),
            font=("Arial", 15),
            text_color="#000000",
            justify="center"
        )

        description.pack(pady=10)

        self.dataset_name_label = ctk.CTkLabel(
            section,
            text="No dataset currently loaded.",
            font=("Arial", 14, "bold"),
            text_color="#000000"
        )

        self.dataset_name_label.pack(pady=(25, 10))

        self.dataset_status_label = ctk.CTkLabel(
            section,
            text="Import a CSV file to begin your analysis.",
            font=("Arial", 13),
            text_color="#555555"
        )

        self.dataset_status_label.pack(pady=(0, 30))

    # --------------------------------------------------
    # UPDATE STATISTICS
    # --------------------------------------------------

    def update_statistics(self):

        df = self.app.dataset

        if df is None:

            statistics = {
                "total_rows": 0,
                "total_columns": 0,
                "missing_values": 0,
                "duplicate_rows": 0
            }

            dataset_name = "No dataset currently loaded."

            status = "Import a CSV file to begin your analysis."

        else:

            statistics = {
                "total_rows": len(df.index),
                "total_columns": len(df.columns),
                "missing_values": int(df.isna().sum().sum()),
                "duplicate_rows": int(df.duplicated().sum())
            }

            dataset_path = self.app.dataset_path

            if dataset_path:
                dataset_name = os.path.basename(dataset_path)
            else:
                dataset_name = "Imported Dataset"

            status = "Your dataset is ready for analysis."

        # UPDATE STATISTIC CARDS

        for key, value in statistics.items():

            self.statistic_labels[key].configure(
                text=f"{value:,}"
            )

        # UPDATE DATASET INFORMATION

        self.dataset_name_label.configure(
            text=f"Current Dataset: {dataset_name}"
        )

        self.dataset_status_label.configure(
            text=status
        )