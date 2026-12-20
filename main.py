import os
import customtkinter as ctk
from PIL import Image

from gui.dashboard import DashboardPage
from gui.import_data import ImportDatasetPage
from gui.data_explorer import DataExplorerPage
from gui.data_preparation import DataPreparationPage
from gui.feature_engineering import FeatureEngineeringPage
from gui.regression import RegressionPage
from gui.classification import ClassificationPage
from gui.clustering import ClusteringPage
from gui.visualization import VisualizationPage
from gui.help_manual import HelpManualPage


class SorSUDataLab(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SorSU DataLab")
        self.geometry("1400x850")
        self.minsize(1100, 700)

        ctk.set_appearance_mode("light")

        # --------------------------------------------------
        # APPLICATION PATHS
        # --------------------------------------------------

        self.project_directory = os.path.dirname(
            os.path.abspath(__file__)
        )

        self.asset_directory = os.path.join(
            self.project_directory,
            "assets"
        )

        self.sorsu_logo_path = os.path.join(
            self.asset_directory,
            "sorsu_logo.png"
        )

        self.cict_logo_path = os.path.join(
            self.asset_directory,
            "cict_logo.png"
        )

        # --------------------------------------------------
        # APPLICATION DATA
        # --------------------------------------------------

        self.dataset = None
        self.dataset_path = None

        self.preprocessing_history = []

        self.preprocessing_settings = {
            "numeric_imputation": "Median",
            "categorical_imputation": "Most Frequent",
            "scaling": "Standardization",
            "encoding": "One-Hot Encoding"
        }

        self.feature_engineering_history = []

        # --------------------------------------------------
        # INITIALIZE APPLICATION
        # --------------------------------------------------

        self.create_layout()

        self.show_dashboard()

    # --------------------------------------------------
    # LOAD LOGO
    # --------------------------------------------------

    def load_logo(self, logo_path, max_size=(75, 75)):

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
    # MAIN LAYOUT
    # --------------------------------------------------

    def create_layout(self):

        self.main_container = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=0
        )

        self.main_container.pack(
            fill="both",
            expand=True
        )

        self.main_container.grid_columnconfigure(1, weight=1)
        self.main_container.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(
            self.main_container,
            width=250,
            fg_color="#800000",
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        self.content = ctk.CTkFrame(
            self.main_container,
            fg_color="#FFFFFF",
            corner_radius=0
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.create_sidebar()

    # --------------------------------------------------
    # SIDEBAR
    # --------------------------------------------------

    def create_sidebar(self):

        # LOGO CONTAINER

        logo_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="#800000"
        )

        logo_frame.pack(
            fill="x",
            padx=15,
            pady=(25, 15)
        )

        self.sorsu_logo = self.load_logo(
            self.sorsu_logo_path,
            (75, 75)
        )

        self.cict_logo = self.load_logo(
            self.cict_logo_path,
            (75, 75)
        )

        if self.sorsu_logo:

            ctk.CTkLabel(
                logo_frame,
                text="",
                image=self.sorsu_logo
            ).pack(
                side="left",
                expand=True,
                padx=5
            )

        if self.cict_logo:

            ctk.CTkLabel(
                logo_frame,
                text="",
                image=self.cict_logo
            ).pack(
                side="left",
                expand=True,
                padx=5
            )

        # APPLICATION TITLE

        ctk.CTkLabel(
            self.sidebar,
            text="SorSU DataLab",
            font=("Arial", 24, "bold"),
            text_color="#FFFFFF"
        ).pack(
            anchor="w",
            padx=25,
            pady=(5, 5)
        )

        ctk.CTkLabel(
            self.sidebar,
            text="Data Analysis Platform",
            font=("Arial", 11),
            text_color="#AAAAAA"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 25)
        )

        # NAVIGATION ITEMS

        navigation_items = [
            "Dashboard",
            "Import Dataset",
            "Data Explorer",
            "Data Preparation",
            "Feature Engineering",
            "Regression",
            "Classification",
            "Clustering",
            "Visualization",
            "Help / Manual"
        ]

        self.navigation_buttons = {}

        for item in navigation_items:

            button = ctk.CTkButton(
                self.sidebar,
                text=item,
                anchor="w",
                height=42,
                corner_radius=6,
                fg_color="#800000",
                hover_color="#5C0000",
                text_color="#FFFFFF",
                font=("Arial", 13),
                command=lambda page=item: self.navigate(page)
            )

            button.pack(
                fill="x",
                padx=15,
                pady=3
            )

            self.navigation_buttons[item] = button

    # --------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------

    def navigate(self, page):

        for name, button in self.navigation_buttons.items():

            if name == page:

                button.configure(
                    fg_color="#FFFFFF",
                    text_color="#000000",
                    hover_color="#FBFB73"
                )

            else:

                button.configure(
                    fg_color="#800000",
                    text_color="#FFFFFF",
                    hover_color="#5C0000"
                )

        if page == "Dashboard":
            self.show_dashboard()

        elif page == "Import Dataset":
            self.show_import_dataset()

        elif page == "Data Explorer":
            self.show_data_explorer()

        elif page == "Data Preparation":
            self.show_data_preparation()

        elif page == "Feature Engineering":
            self.show_feature_engineering()

        elif page == "Regression":
            self.show_regression()

        elif page == "Classification":
            self.show_classification()

        elif page == "Clustering":
            self.show_clustering()

        elif page == "Visualization":
            self.show_visualization()

        elif page == "Help / Manual":
            self.show_help_manual()

    # --------------------------------------------------
    # CLEAR CONTENT
    # --------------------------------------------------

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    # --------------------------------------------------
    # DASHBOARD
    # --------------------------------------------------

    def show_dashboard(self):

        self.clear_content()

        DashboardPage(
            self.content,
            self
        )

    # --------------------------------------------------
    # IMPORT DATASET
    # --------------------------------------------------

    def show_import_dataset(self):

        self.clear_content()

        page = ImportDatasetPage(
            self.content,
            self
        )

        page.pack(
            fill="both",
            expand=True
        )

    # --------------------------------------------------
    # DATA EXPLORER
    # --------------------------------------------------

    def show_data_explorer(self):

        self.clear_content()

        DataExplorerPage(
            self.content,
            self
        )

    # --------------------------------------------------
    # DATA PREPARATION
    # --------------------------------------------------

    def show_data_preparation(self):

        self.clear_content()

        page = DataPreparationPage(
            self.content,
            self
        )

        page.pack(
            fill="both",
            expand=True
        )

    # --------------------------------------------------
    # FEATURE ENGINEERING
    # --------------------------------------------------

    def show_feature_engineering(self):

        self.clear_content()

        page = FeatureEngineeringPage(
            self.content,
            self
        )

        page.pack(
            fill="both",
            expand=True
        )

    # --------------------------------------------------
    # REGRESSION
    # --------------------------------------------------

    def show_regression(self):

        self.clear_content()

        RegressionPage(
            self.content,
            self
        )

    # --------------------------------------------------
    # CLASSIFICATION
    # --------------------------------------------------

    def show_classification(self):

        self.clear_content()

        ClassificationPage(
            self.content,
            self
        )

    # --------------------------------------------------
    # CLUSTERING
    # --------------------------------------------------

    def show_clustering(self):

        self.clear_content()

        ClusteringPage(
            self.content,
            self
        )

    # --------------------------------------------------
    # VISUALIZATION
    # --------------------------------------------------

    def show_visualization(self):

        self.clear_content()

        VisualizationPage(
            self.content,
            self
        )

    # --------------------------------------------------
    # HELP / USER MANUAL
    # --------------------------------------------------

    def show_help_manual(self):

        self.clear_content()

        HelpManualPage(
            self.content,
            self
        )


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    app = SorSUDataLab()
    app.mainloop()