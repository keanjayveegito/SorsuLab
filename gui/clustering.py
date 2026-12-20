
import customtkinter as ctk
import tkinter as tk
import pandas as pd

from pathlib import Path
from tkinter import ttk, messagebox, filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.clustering import train_clustering


class ClusteringPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(parent, fg_color="#FFFFFF")

        self.app = app
        self.df = self.app.dataset

        self.predictor_variables = {}
        self.result = None
        self.canvas = None

        self.pack(fill="both", expand=True)

        self.create_interface()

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
        self.create_feature_selection()
        self.create_clustering_settings()
        self.create_run_button()
        self.create_results_section()

    def create_header(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Clustering",
            font=("Arial", 28, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 5))

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Group similar records using K-Means Clustering.",
            font=("Arial", 13),
            text_color="#555555"
        ).pack(anchor="w", pady=(0, 20))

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

        cards = [
            ("Total Rows", len(self.df)),
            ("Total Columns", len(self.df.columns)),
            ("Missing Values", int(self.df.isna().sum().sum()))
        ]

        for title, value in cards:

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
                padx=(0, 12)
            )

            ctk.CTkLabel(
                card,
                text=str(value),
                font=("Arial", 25, "bold"),
                text_color="#000000"
            ).pack(pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 12),
                text_color="#555555"
            ).pack(pady=(0, 15))

    def create_feature_selection(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Feature Selection",
            font=("Arial", 18, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 10))

        ctk.CTkLabel(
            self.scrollable_frame,
            text=(
                "Select the columns that the algorithm should use "
                "to identify groups."
            ),
            font=("Arial", 12),
            text_color="#555555"
        ).pack(anchor="w", pady=(0, 10))

        feature_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        feature_frame.pack(fill="x", pady=(0, 15))

        for column in self.df.columns:

            if self.df[column].isna().all():
                continue

            normalized_name = str(column).lower().strip()

            is_identifier = (
                normalized_name == "id"
                or normalized_name.endswith("_id")
                or normalized_name == "record_id"
            )

            variable = tk.BooleanVar(
                value=not is_identifier
            )

            self.predictor_variables[column] = variable

            checkbox = ctk.CTkCheckBox(
                feature_frame,
                text=str(column),
                variable=variable,
                font=("Arial", 12),
                text_color="#000000",
                fg_color="#800000",
                hover_color="#5C0000",
                border_color="#800000",
                checkmark_color="#FFFFFF"
            )

            checkbox.pack(
                anchor="w",
                pady=5
            )

    def create_clustering_settings(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Clustering Settings",
            font=("Arial", 18, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(15, 10))

        settings_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        settings_frame.pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(
            settings_frame,
            text="Clustering Algorithm",
            font=("Arial", 12, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 5))

        self.algorithm_dropdown = ctk.CTkOptionMenu(
            settings_frame,
            values=["K-Means"],
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.algorithm_dropdown.pack(
            anchor="w",
            pady=(0, 15)
        )

        ctk.CTkLabel(
            settings_frame,
            text="Number of Clusters",
            font=("Arial", 12, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(0, 5))

        self.cluster_dropdown = ctk.CTkOptionMenu(
            settings_frame,
            values=[str(number) for number in range(2, 11)],
            fg_color="#800000",
            button_color="#800000",
            button_hover_color="#5C0000",
            text_color="#FFFFFF"
        )

        self.cluster_dropdown.set("3")

        self.cluster_dropdown.pack(
            anchor="w",
            pady=(0, 15)
        )

    def create_run_button(self):

        self.run_button = ctk.CTkButton(
            self.scrollable_frame,
            text="Run Clustering",
            command=self.run_clustering,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            font=("Arial", 13, "bold"),
            height=40
        )

        self.run_button.pack(
            anchor="w",
            pady=(10, 20)
        )

    def create_results_section(self):

        ctk.CTkLabel(
            self.scrollable_frame,
            text="Clustering Results",
            font=("Arial", 20, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(15, 10))

        self.results_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        self.results_frame.pack(
            fill="both",
            expand=True,
            pady=(0, 20)
        )

        self.results_placeholder = ctk.CTkLabel(
            self.results_frame,
            text="Run clustering to view the results.",
            font=("Arial", 13),
            text_color="#555555"
        )

        self.results_placeholder.pack(anchor="w")

    def run_clustering(self):

        selected_features = [
            column
            for column, variable in self.predictor_variables.items()
            if variable.get()
        ]

        if not selected_features:
            messagebox.showwarning(
                "Feature Selection",
                "Please select at least one feature."
            )
            return

        n_clusters = int(self.cluster_dropdown.get())

        self.run_button.configure(
            state="disabled",
            text="Processing..."
        )

        self.update_idletasks()

        try:

            self.result = train_clustering(
                df=self.df,
                feature_columns=selected_features,
                n_clusters=n_clusters,
                random_state=42,
                preprocessing_settings=self.app.preprocessing_settings
            )

            self.display_results()

        except Exception as error:

            self.result = None

            messagebox.showerror(
                "Clustering Error",
                str(error)
            )

        finally:

            self.run_button.configure(
                state="normal",
                text="Run Clustering"
            )

    def display_results(self):

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        result = self.result

        metrics_frame = ctk.CTkFrame(
            self.results_frame,
            fg_color="transparent"
        )

        metrics_frame.pack(fill="x", pady=(0, 20))

        silhouette = result["silhouette_score"]

        silhouette_text = (
            f"{silhouette:.4f}"
            if silhouette is not None
            else "Not available"
        )

        metrics = [
            ("Total Records", result["total_rows"]),
            ("Number of Clusters", result["number_of_clusters"]),
            ("Silhouette Score", silhouette_text),
            ("Inertia", f"{result['inertia']:.4f}")
        ]

        for title, value in metrics:

            card = ctk.CTkFrame(
                metrics_frame,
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
                font=("Arial", 20, "bold"),
                text_color="#000000"
            ).pack(pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 11),
                text_color="#555555"
            ).pack(pady=(0, 15))

        ctk.CTkLabel(
            self.results_frame,
            text="Cluster Distribution",
            font=("Arial", 17, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(10, 10))

        for cluster, count in result["cluster_counts"].items():

            ctk.CTkLabel(
                self.results_frame,
                text=f"{cluster}: {count} records",
                font=("Arial", 13),
                text_color="#000000"
            ).pack(anchor="w", pady=3)

        ctk.CTkLabel(
            self.results_frame,
            text="Cluster Visualization",
            font=("Arial", 17, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(25, 10))

        figure = Figure(
            figsize=(8, 5),
            dpi=100
        )

        axis = figure.add_subplot(111)

        labels = result["cluster_labels"]

        scatter = axis.scatter(
            result["results"]["Cluster_X"],
            result["results"]["Cluster_Y"],
            c=labels,
            cmap="gray",
            s=35,
            alpha=0.8
        )

        axis.set_title("K-Means Clustering Visualization")
        axis.set_xlabel("Principal Component 1")
        axis.set_ylabel("Principal Component 2")
        axis.grid(alpha=0.2)

        figure.colorbar(
            scatter,
            ax=axis,
            label="Cluster"
        )

        figure.tight_layout()

        self.canvas = FigureCanvasTkAgg(
            figure,
            master=self.results_frame
        )

        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            pady=(0, 20)
        )

        ctk.CTkLabel(
            self.results_frame,
            text="Cluster Assignments Preview",
            font=("Arial", 17, "bold"),
            text_color="#000000"
        ).pack(anchor="w", pady=(20, 10))

        self.create_assignment_table()

        # Export button
        self.export_button = ctk.CTkButton(
            self.results_frame,
            text="Export Clustering Results",
            command=self.export_results,
            fg_color="#800000",
            hover_color="#5C0000",
            text_color="#FFFFFF",
            font=("Arial", 13, "bold"),
            height=40
        )

        self.export_button.pack(
            anchor="w",
            pady=(10, 20)
        )

    def create_assignment_table(self):

        table_frame = ctk.CTkFrame(
            self.results_frame,
            fg_color="transparent"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            pady=(0, 20)
        )

        columns = ("record", "cluster")

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=10
        )

        table.heading("record", text="Record")
        table.heading("cluster", text="Assigned Cluster")

        table.column(
            "record",
            width=150,
            anchor="center"
        )

        table.column(
            "cluster",
            width=200,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview
        )

        table.configure(
            yscrollcommand=scrollbar.set
        )

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        preview = self.result["results"].head(100)

        for index, row in preview.iterrows():

            table.insert(
                "",
                "end",
                values=(
                    index + 1,
                    row["Cluster"]
                )
            )

    def export_results(self):

        if self.result is None:
            messagebox.showwarning(
                "Export Results",
                "Please run clustering before exporting."
            )
            return

        try:

            file_path = filedialog.asksaveasfilename(
                title="Export Clustering Results",
                defaultextension=".csv",
                initialfile="cluster_assignments.csv",
                filetypes=[
                    ("CSV Files", "*.csv")
                ]
            )

            if not file_path:
                return

            selected_path = Path(file_path)

            output_folder = selected_path.parent
            file_stem = selected_path.stem

            # 1. Cluster assignments
            assignments = self.result["results"].copy()

            assignments.insert(
                0,
                "Record Number",
                range(1, len(assignments) + 1)
            )

            assignments_path = selected_path

            assignments.to_csv(
                assignments_path,
                index=False,
                encoding="utf-8-sig"
            )

            # 2. Cluster summary
            cluster_summary = pd.DataFrame(
                [
                    {
                        "Cluster": cluster,
                        "Number of Records": count
                    }
                    for cluster, count
                    in self.result["cluster_counts"].items()
                ]
            )

            cluster_summary["Percentage"] = (
                cluster_summary["Number of Records"]
                / max(len(assignments), 1)
                * 100
            ).round(2)

            summary_path = output_folder / f"{file_stem}_summary.csv"

            cluster_summary.to_csv(
                summary_path,
                index=False,
                encoding="utf-8-sig"
            )

            # 3. Clustering metrics
            silhouette = self.result["silhouette_score"]

            metrics_df = pd.DataFrame([
                {
                    "Algorithm": self.algorithm_dropdown.get(),
                    "Number of Clusters": self.result["number_of_clusters"],
                    "Total Records": self.result["total_rows"],
                    "Selected Features": ", ".join(
                        self.result.get(
                            "feature_columns",
                            [
                                column
                                for column, variable
                                in self.predictor_variables.items()
                                if variable.get()
                            ]
                        )
                    ),
                    "Silhouette Score": silhouette,
                    "Inertia": self.result["inertia"],
                    "Removed Missing Rows": self.result.get(
                        "removed_missing_rows",
                        0
                    )
                }
            ])

            metrics_path = output_folder / f"{file_stem}_metrics.csv"

            metrics_df.to_csv(
                metrics_path,
                index=False,
                encoding="utf-8-sig"
            )

            # 4. Preprocessing settings
            preprocessing_settings = self.app.preprocessing_settings

            settings_df = pd.DataFrame([
                {
                    "Setting": setting,
                    "Selected Value": value
                }
                for setting, value in preprocessing_settings.items()
            ])

            settings_df.loc[len(settings_df)] = {
                "Setting": "Number of Clusters",
                "Selected Value": self.cluster_dropdown.get()
            }

            settings_df.loc[len(settings_df)] = {
                "Setting": "Algorithm",
                "Selected Value": self.algorithm_dropdown.get()
            }

            settings_path = output_folder / f"{file_stem}_settings.csv"

            settings_df.to_csv(
                settings_path,
                index=False,
                encoding="utf-8-sig"
            )

            messagebox.showinfo(
                "Export Successful",
                (
                    "Clustering results exported successfully!\n\n"
                    f"1. Assignments:\n{assignments_path}\n\n"
                    f"2. Cluster Summary:\n{summary_path}\n\n"
                    f"3. Metrics:\n{metrics_path}\n\n"
                    f"4. Settings:\n{settings_path}"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                f"Unable to export clustering results:\n\n{error}"
            )
