import threading
import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from analyzer import Analyzer
import os
import sys
import json

# --- LAVENDER THEME CONFIGURATION (Embedded) ---
LAVENDER_THEME_DATA = {
    "CTkFont": {
        "macOS": {
            "family": "SF Display",
            "size": 13,
            "weight": "normal"
        },
        "Windows": {
            "family": "Segoe UI",
            "size": 13,
            "weight": "normal"
        },
        "Linux": {
            "family": "Roboto",
            "size": 13,
            "weight": "normal"
        }
    },
    "CTk": {
        "fg_color": ["#f0f0f0", "#1a1a1c"]
    },
    "CTkToplevel": {
        "fg_color": ["#f0f0f0", "#1a1a1c"]
    },
    "CTkFrame": {
        "corner_radius": 6,
        "border_width": 0,
        "fg_color": ["#e8e0f0", "#2b2b2e"],
        "top_fg_color": ["#e0d8e8", "#252528"],
        "border_color": ["#9575CD", "#7E57C2"]
    },
    "CTkButton": {
        "corner_radius": 6,
        "border_width": 0,
        "fg_color": ["#9575CD", "#9575CD"],
        "hover_color": ["#7E57C2", "#7E57C2"],
        "border_color": ["#7E57C2", "#7E57C2"],
        "text_color": ["#ffffff", "#ffffff"],
        "text_color_disabled": ["gray74", "gray60"]
    },
    "CTkLabel": {
        "corner_radius": 0,
        "fg_color": "transparent",
        "text_color": ["#1a1a1c", "#f0f0f0"]
    },
    "CTkEntry": {
        "corner_radius": 6,
        "border_width": 2,
        "fg_color": ["#f0f0f0", "#343638"],
        "border_color": ["#9575CD", "#7E57C2"],
        "text_color": ["#1a1a1c", "#f0f0f0"],
        "placeholder_text_color": ["gray52", "gray62"]
    },
    "CTkCheckBox": {
        "corner_radius": 6,
        "border_width": 3,
        "fg_color": ["#9575CD", "#9575CD"],
        "border_color": ["#7E57C2", "#7E57C2"],
        "hover_color": ["#7E57C2", "#7E57C2"],
        "checkmark_color": ["#ffffff", "#ffffff"],
        "text_color": ["#1a1a1c", "#f0f0f0"],
        "text_color_disabled": ["gray60", "gray45"]
    },
    "CTkSwitch": {
        "corner_radius": 1000,
        "border_width": 3,
        "button_length": 0,
        "fg_color": ["#939BA2", "#4A4D50"],
        "progress_color": ["#9575CD", "#9575CD"],
        "button_color": ["gray36", "#D6D6D6"],
        "button_hover_color": ["gray20", "gray100"],
        "text_color": ["#1a1a1c", "#f0f0f0"],
        "text_color_disabled": ["gray60", "gray45"]
    },
    "CTkRadioButton": {
        "corner_radius": 1000,
        "border_width_checked": 6,
        "border_width_unchecked": 3,
        "fg_color": ["#9575CD", "#9575CD"],
        "border_color": ["#7E57C2", "#7E57C2"],
        "hover_color": ["#7E57C2", "#7E57C2"],
        "text_color": ["#1a1a1c", "#f0f0f0"],
        "text_color_disabled": ["gray60", "gray45"]
    },
    "CTkProgressBar": {
        "corner_radius": 1000,
        "border_width": 0,
        "fg_color": ["#939BA2", "#4A4D50"],
        "progress_color": ["#9575CD", "#9575CD"],
        "border_color": ["#7E57C2", "#7E57C2"]
    },
    "CTkSlider": {
        "corner_radius": 1000,
        "button_corner_radius": 1000,
        "border_width": 6,
        "button_length": 0,
        "fg_color": ["#939BA2", "#4A4D50"],
        "progress_color": ["#9575CD", "#9575CD"],
        "button_color": ["#9575CD", "#9575CD"],
        "button_hover_color": ["#7E57C2", "#7E57C2"]
    },
    "CTkOptionMenu": {
        "corner_radius": 6,
        "fg_color": ["#9575CD", "#9575CD"],
        "button_color": ["#7E57C2", "#7E57C2"],
        "button_hover_color": ["#6A4CAD", "#6A4CAD"],
        "text_color": ["#ffffff", "#ffffff"],
        "text_color_disabled": ["gray74", "gray60"]
    },
    "CTkComboBox": {
        "corner_radius": 6,
        "border_width": 2,
        "fg_color": ["#f0f0f0", "#343638"],
        "border_color": ["#9575CD", "#7E57C2"],
        "button_color": ["#9575CD", "#9575CD"],
        "button_hover_color": ["#7E57C2", "#7E57C2"],
        "text_color": ["#1a1a1c", "#f0f0f0"],
        "text_color_disabled": ["gray50", "gray45"],
        "dropdown_fg_color": ["#f0f0f0", "#343638"],
        "dropdown_hover_color": ["#9575CD", "#7E57C2"],
        "dropdown_text_color": ["#1a1a1c", "#f0f0f0"]
    },
    "CTkScrollbar": {
        "corner_radius": 1000,
        "border_spacing": 4,
        "fg_color": "transparent",
        "button_color": ["gray55", "gray41"],
        "button_hover_color": ["gray40", "gray53"]
    },
    "CTkSegmentedButton": {
        "corner_radius": 6,
        "border_width": 2,
        "fg_color": ["#939BA2", "#4A4D50"],
        "selected_color": ["#9575CD", "#9575CD"],
        "selected_hover_color": ["#7E57C2", "#7E57C2"],
        "unselected_color": ["#939BA2", "#4A4D50"],
        "unselected_hover_color": ["gray70", "gray41"],
        "text_color": ["#ffffff", "#ffffff"],
        "text_color_disabled": ["gray74", "gray60"]
    },
    "CTkTextbox": {
        "corner_radius": 6,
        "border_width": 0,
        "fg_color": ["gray100", "#1a1a1c"],
        "border_color": ["#9575CD", "#7E57C2"],
        "text_color": ["#1a1a1c", "#f0f0f0"],
        "scrollbar_button_color": ["gray55", "gray41"],
        "scrollbar_button_hover_color": ["gray40", "gray53"]
    },
    "CTkScrollableFrame": {
        "label_fg_color": ["#9575CD", "#9575CD"]
    },
    "CTkTabview": {
        "corner_radius": 6,
        "fg_color": ["#e8e0f0", "#2b2b2e"],
        "segmented_button": {
            "corner_radius": 6,
            "border_width": 2,
            "fg_color": ["#939BA2", "#4A4D50"],
            "selected_color": ["#9575CD", "#9575CD"],
            "selected_hover_color": ["#7E57C2", "#7E57C2"],
            "unselected_color": ["#939BA2", "#4A4D50"],
            "unselected_hover_color": ["gray70", "gray41"],
            "text_color": ["#ffffff", "#ffffff"],
            "text_color_disabled": ["gray74", "gray60"]
        }
    },
    "DropdownMenu": {
        "fg_color": ["gray90", "gray20"],
        "hover_color": ["#9575CD", "#7E57C2"],
        "text_color": ["gray10", "gray90"]
    }
}

# Theme JSON file path
MY_LAVENDER_THEME_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "my_lavender_theme.json")

def setup_lavender_theme():
    """Write the embedded lavender theme to a JSON file and load it."""
    try:
        with open(MY_LAVENDER_THEME_PATH, "w", encoding="utf-8") as f:
            json.dump(LAVENDER_THEME_DATA, f, indent=4)
        customtkinter.set_default_color_theme(MY_LAVENDER_THEME_PATH)
        print(f"Lavender theme loaded from: {MY_LAVENDER_THEME_PATH}")
    except Exception as e:
        print(f"Could not write theme file: {e}")
        # Fallback to default if write fails
        customtkinter.set_default_color_theme("blue")

# --- APPEARANCE SETTINGS ---
customtkinter.set_appearance_mode("System")
setup_lavender_theme()


class ModernSortingApp(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Algorithm Performance Analyzer Pro")
        self.geometry("1280x850")
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.analyzer = Analyzer()
        self.results_df = None
        
        self.algo_vars = {}
        self.size_vars = {}
        self.custom_size_var = tk.StringVar()
        self.use_custom_size = tk.BooleanVar()
        self.dtype_var = customtkinter.StringVar(value="Random")

        self._build_layout()

    def _build_layout(self):
        # 1. SIDEBAR
        self.sidebar = customtkinter.CTkFrame(self, width=280, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(10, weight=1) 

        self.logo_label = customtkinter.CTkLabel(
            self.sidebar, 
            text="⚡ ALGO ANALYZER", 
            font=("Segoe UI", 20, "bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))


        # --- CONFIGURATION ---
        self.config_frame = customtkinter.CTkFrame(self.sidebar, fg_color="transparent")
        self.config_frame.grid(row=2, column=0, padx=10, pady=10, sticky="ew")
        
        customtkinter.CTkLabel(
            self.config_frame, 
            text="Data Size (N)", 
            font=("Segoe UI", 14, "bold"), 
            anchor="w"
        ).pack(fill="x", padx=5)

        target_sizes = [(1000, "1K"), (10000, "10K"), (100000, "100K")]
        for i, (size_val, label_text) in enumerate(target_sizes):
            var = customtkinter.BooleanVar(value=(size_val < 100000))
            chk = customtkinter.CTkCheckBox(self.config_frame, text=label_text, variable=var)
            chk.pack(anchor="w", padx=10, pady=5)
            self.size_vars[size_val] = var

        self.custom_row = customtkinter.CTkFrame(self.config_frame, fg_color="transparent")
        self.custom_row.pack(fill="x", padx=5, pady=5)
        
        cb_custom = customtkinter.CTkCheckBox(
            self.custom_row, 
            text="Custom:", 
            variable=self.use_custom_size, 
            width=70
        )
        cb_custom.pack(side="left")
        
        custom_entry = customtkinter.CTkEntry(
            self.custom_row, 
            textvariable=self.custom_size_var, 
            width=80, 
            placeholder_text="Ex: 5000"
        )
        custom_entry.pack(side="left", padx=5)

        # --- ALGORITHMS ---
        self.algo_frame = customtkinter.CTkFrame(self.sidebar, fg_color="transparent")
        self.algo_frame.grid(row=3, column=0, padx=10, pady=10, sticky="ew")

        customtkinter.CTkLabel(
            self.algo_frame, 
            text="Algorithms", 
            font=("Segoe UI", 14, "bold"), 
            anchor="w"
        ).pack(fill="x", padx=5)

        algos = ["Quick Sort", "Heap Sort", "Shell Sort", "Merge Sort", "Radix Sort"]
        for algo in algos:
            var = customtkinter.BooleanVar(value=True)
            chk = customtkinter.CTkCheckBox(self.algo_frame, text=algo, variable=var)
            chk.pack(anchor="w", padx=10, pady=5)
            self.algo_vars[algo] = var
            
        btn_info = customtkinter.CTkButton(
            self.algo_frame, 
            text="ℹ️ Algorithm Details", 
            fg_color="transparent", 
            border_width=1,
            border_color="#9575CD",
            hover_color="#7E57C2",
            command=self.show_algo_info
        )
        btn_info.pack(pady=10)

        # --- APPEARANCE MODE SELECTOR ---
        self.appearance_frame = customtkinter.CTkFrame(self.sidebar, fg_color="transparent")
        self.appearance_frame.grid(row=4, column=0, padx=10, pady=10, sticky="ew")

        customtkinter.CTkLabel(
            self.appearance_frame, 
            text="Appearance Mode:", 
            font=("Segoe UI", 14, "bold"), 
            anchor="w"
        ).pack(fill="x", padx=5)

        self.appearance_mode_var = customtkinter.StringVar(value="System")
        self.appearance_menu = customtkinter.CTkOptionMenu(
            self.appearance_frame,
            values=["System", "Dark", "Light"],
            variable=self.appearance_mode_var,
            command=self._change_appearance_mode
        )
        self.appearance_menu.pack(fill="x", padx=10, pady=5)

        # --- ACTIONS ---
        self.action_frame = customtkinter.CTkFrame(self.sidebar, fg_color="transparent")
        self.action_frame.grid(row=11, column=0, padx=10, pady=20, sticky="ew")

        self.status_lbl = customtkinter.CTkLabel(
            self.action_frame, 
            text="Ready to start", 
            text_color="gray"
        )
        self.status_lbl.pack(pady=5)

        self.progress = customtkinter.CTkProgressBar(self.action_frame)
        self.progress.pack(fill="x", pady=(0, 10))
        self.progress.set(0)

        self.run_btn = customtkinter.CTkButton(
            self.action_frame, 
            text="🚀 START ANALYSIS", 
            command=self.run_analysis, 
            height=40, 
            font=("Segoe UI", 14, "bold")
        )
        self.run_btn.pack(fill="x")

        # 2. MAIN PANEL
        self.main_area = customtkinter.CTkFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.tabview = customtkinter.CTkTabview(self.main_area)
        self.tabview.pack(fill="both", expand=True)
        
        self.tabview.add("Charts")
        self.tabview.add("Raw Data")

        # Charts Tab
        self.chart_frame = self.tabview.tab("Charts")
        
        ctrl_bar = customtkinter.CTkFrame(self.chart_frame, fg_color="transparent")
        ctrl_bar.pack(fill="x", pady=10)
        
        customtkinter.CTkLabel(ctrl_bar, text="Dataset Type:").pack(side="left", padx=(0, 10))
        self.dtype_combo = customtkinter.CTkComboBox(
            ctrl_bar, 
            variable=self.dtype_var, 
            values=["Random", "Reverse Sorted", "Partially Sorted", "Already Sorted"],
            state="readonly", 
            width=180,
            command=lambda value: self.run_analysis()
        )
        self.dtype_combo.pack(side="left")

        self.graph_mode = customtkinter.CTkSegmentedButton(
            ctrl_bar, 
            values=["Time (s)", "Memory (KB)"],
            command=self.plot_graph
        )
        self.graph_mode.set("Time (s)")
        self.graph_mode.pack(side="right", padx=10)

        self.graph_container = customtkinter.CTkFrame(self.chart_frame, fg_color="transparent")
        self.graph_container.pack(fill="both", expand=True)

        # Raw Data Tab
        self.table_frame = self.tabview.tab("Raw Data")
        self._setup_treeview()

        # Dashboard Tab
        self.tabview.add("Dashboard")
        self.dashboard_frame = self.tabview.tab("Dashboard")
        self.dashboard_container = customtkinter.CTkScrollableFrame(self.dashboard_frame, fg_color="transparent")
        self.dashboard_container.pack(fill="both", expand=True, padx=10, pady=10)

    def _setup_treeview(self):
        """Setup the Treeview with modern lavender styling."""
        style = ttk.Style()
        try: 
            style.theme_use("alt")
        except: 
            style.theme_use("default")
        
        # Lavender theme colors for Treeview
        header_bg = "#7E57C2"       # Dark Purple for header
        header_text = "white"
        row_bg = "#2b2b2e"          # Dark gray for rows
        row_text = "white"
        selected_bg = "#9575CD"     # Light Purple for selected row
            
        style.configure("Treeview", 
                        background=row_bg, 
                        foreground=row_text, 
                        fieldbackground=row_bg,
                        borderwidth=0,
                        rowheight=28,
                        font=("Segoe UI", 10))
        
        style.map('Treeview', 
                  background=[('selected', selected_bg)], 
                  foreground=[('selected', 'white')])
        
        style.configure("Treeview.Heading", 
                        background=header_bg, 
                        foreground=header_text, 
                        font=('Segoe UI', 10, 'bold'),
                        relief="flat",
                        borderwidth=0)
        
        style.map("Treeview.Heading", 
                  background=[('active', selected_bg), ('pressed', '#6A4CAD')])

        tree_container = customtkinter.CTkFrame(self.table_frame, fg_color="transparent")
        tree_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        cols = ("Algorithm", "Data Type", "Size", "Time (s)", "Memory (KB)")
        self.tree = ttk.Treeview(tree_container, columns=cols, show="headings", style="Treeview")
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Style scrollbar for dark theme
        style.configure("Vertical.TScrollbar", 
                        background="#4A4D50",
                        troughcolor="#2b2b2e",
                        arrowcolor="#9575CD")
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _change_appearance_mode(self, new_mode: str):
        """Change the application appearance mode (System/Dark/Light)."""
        customtkinter.set_appearance_mode(new_mode)

    def show_algo_info(self):
        info_text = (
            "🚀 Quick Sort:\n   • Time: O(N log N) (Avg)\n   • Space: O(log N)\n\n"
            "🌳 Heap Sort:\n   • Time: O(N log N)\n   • Space: O(1)\n\n"
            "🐚 Shell Sort:\n   • Time: Depends on gap\n   • Space: O(1)\n\n"
            "🤝 Merge Sort:\n   • Time: O(N log N)\n   • Space: O(N)\n\n"
            "🔢 Radix Sort:\n   • Time: O(d*(N+k))\n   • Space: O(N+k)"
        )
        messagebox.showinfo("Algorithm Complexity Guide", info_text)

    def plot_graph(self, metric_value=None):
        """Plot the performance graph with robust error handling."""
        try:
            # Get metric value from segmented button if not provided
            if metric_value is None:
                metric_value = self.graph_mode.get()

            # Validate DataFrame exists and has data
            if self.results_df is None:
                messagebox.showwarning("No Data", "Please run the analysis first.")
                return
            
            if self.results_df.empty:
                messagebox.showwarning("No Data", "Please run the analysis first.")
                return

            # Clear existing graph widgets
            for widget in self.graph_container.winfo_children():
                widget.destroy()

            # Get selected dataset type
            selected_dtype = self.dtype_var.get()
            
            # Validate required columns exist
            required_columns = ["Data Type", "Size", "Algorithm", metric_value]
            for col in required_columns:
                if col not in self.results_df.columns:
                    print(f"[plot_graph] Missing column: {col}")
                    return
            
            # Safe filtering using .loc with boolean indexing
            mask = self.results_df["Data Type"] == selected_dtype
            plot_data = self.results_df.loc[mask].copy()

            if plot_data.empty:
                print(f"[plot_graph] No data for data type: {selected_dtype}")
                return

            # Dark theme matplotlib styling (lavender theme)
            plt.style.use('dark_background')
            fig_bg = "#2b2b2e"
            text_color = "white"

            fig, ax = plt.subplots(figsize=(7, 4), dpi=100)
            fig.patch.set_facecolor(fig_bg)
            ax.set_facecolor(fig_bg)

            # Create pivot table for plotting
            pivot_df = plot_data.pivot(index="Size", columns="Algorithm", values=metric_value)
            
            # Use plasma colormap for purple tones
            pivot_df.plot(
                kind='line', 
                marker='o', 
                markersize=8, 
                linewidth=2.5, 
                ax=ax, 
                cmap="plasma"
            )
            
            # Dynamic overlap detection - only change style if lines overlap
            lines = ax.get_lines()
            alternate_styles = ['--', '-.', ':']  # Styles for overlapping lines
            
            for i, line in enumerate(lines):
                # Start with solid line
                line.set_linestyle('-')
                
                # Check for overlap with previous lines
                y_current = line.get_ydata()
                for j, prev_line in enumerate(lines[:i]):
                    y_prev = prev_line.get_ydata()
                    
                    # Check if data overlaps (within tolerance)
                    if len(y_current) == len(y_prev):
                        diff = sum(abs(y1 - y2) for y1, y2 in zip(y_current, y_prev))
                        if diff < 0.0001:  # Near-identical data = overlap
                            # Assign alternating dashed style
                            style_idx = (i - 1) % len(alternate_styles)
                            line.set_linestyle(alternate_styles[style_idx])
                            break
            
            # Title and labels
            ax.set_title(
                f"{selected_dtype} Performance", 
                fontsize=12, 
                pad=15, 
                color=text_color, 
                fontweight="bold"
            )
            ax.set_ylabel(metric_value, fontsize=10, color=text_color)
            ax.set_xlabel("Data Size (N)", fontsize=10, color=text_color)
            
            # Grid and legend styling
            ax.grid(True, linestyle=':', alpha=0.3, color="#9575CD")
            
            # Get the plot lines for interactive legend
            plot_lines = ax.get_lines()
            
            # Create interactive legend
            leg = ax.legend(
                title="Algorithms (Click to Hide)", 
                facecolor=fig_bg, 
                edgecolor="#7E57C2", 
                fontsize=9, 
                labelcolor=text_color,
                title_fontsize=10
            )
            
            # Spine styling
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['bottom'].set_color("#7E57C2")
            ax.spines['left'].set_color("#7E57C2")
            ax.tick_params(colors=text_color, labelsize=9)

            fig.subplots_adjust(left=0.08, right=0.95, top=0.9, bottom=0.15)

            # Embed in Tkinter
            canvas = FigureCanvasTkAgg(fig, master=self.graph_container)
            
            # Create mapping between legend lines and plot lines
            legend_lines = leg.get_lines()
            legend_texts = leg.get_texts()
            
            # Enable picking on legend lines
            for legend_line in legend_lines:
                legend_line.set_picker(5)  # 5 pts tolerance
            
            # Map legend lines to original plot lines
            line_map = {}
            for legend_line, plot_line in zip(legend_lines, plot_lines):
                line_map[legend_line] = plot_line
            
            # Event handler for click-to-hide
            def on_pick(event):
                legend_line = event.artist
                if legend_line not in line_map:
                    return
                    
                plot_line = line_map[legend_line]
                
                # Toggle visibility
                visible = not plot_line.get_visible()
                plot_line.set_visible(visible)
                
                # Change legend line alpha to indicate state
                legend_line.set_alpha(1.0 if visible else 0.3)
                
                # Also change legend text alpha
                for leg_line, leg_text in zip(legend_lines, legend_texts):
                    if leg_line == legend_line:
                        leg_text.set_alpha(1.0 if visible else 0.3)
                        break
                
                # Redraw canvas
                canvas.draw()
            
            # Connect pick event
            canvas.mpl_connect('pick_event', on_pick)
            
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
        except KeyError as e:
            print(f"[plot_graph] KeyError: {e}")
            print(f"[plot_graph] Available columns: {list(self.results_df.columns) if self.results_df is not None else 'None'}")
        except Exception as e:
            print(f"[plot_graph] Error: {type(e).__name__}: {e}")

    def update_dashboard(self):
        """Update the Performance Dashboard with progress bars and donut chart."""
        try:
            # Validate DataFrame
            if self.results_df is None or self.results_df.empty:
                return

            # Clear existing widgets
            for widget in self.dashboard_container.winfo_children():
                widget.destroy()

            # Colors for each algorithm
            algo_colors = {
                "Quick Sort": "#9575CD",
                "Heap Sort": "#FFA726",
                "Shell Sort": "#26A69A",
                "Merge Sort": "#EF5350",
                "Radix Sort": "#42A5F5"
            }
            default_color = "#7E57C2"

            # Group by Algorithm and calculate average time
            avg_times = self.results_df.groupby("Algorithm")["Time (s)"].mean()
            max_avg_time = avg_times.max() if not avg_times.empty else 1

            # Modern font (Montserrat with Segoe UI fallback)
            title_font = ("Montserrat", 20, "bold")
            name_font = ("Montserrat", 14, "bold")
            time_font = ("Montserrat", 12, "bold")

            # Title
            title_label = customtkinter.CTkLabel(
                self.dashboard_container,
                text="Performance Dashboard",
                font=title_font
            )
            title_label.pack(pady=(10, 20))

            # Progress Bars Section
            bars_frame = customtkinter.CTkFrame(self.dashboard_container, fg_color="transparent")
            bars_frame.pack(fill="x", padx=20, pady=10)

            # Animation helper function
            def animate_bar(bar, current_val, target_val, step=0.02):
                if current_val < target_val:
                    new_val = min(current_val + step, target_val)
                    bar.set(new_val)
                    self.after(15, lambda: animate_bar(bar, new_val, target_val, step))

            for algo, avg_time in avg_times.items():
                # Algorithm row frame
                row_frame = customtkinter.CTkFrame(bars_frame, fg_color="transparent")
                row_frame.pack(fill="x", pady=8)

                # Algorithm name
                name_label = customtkinter.CTkLabel(
                    row_frame,
                    text=algo,
                    font=name_font,
                    width=140,
                    anchor="w"
                )
                name_label.pack(side="left", padx=(0, 10))

                # Progress bar
                color = algo_colors.get(algo, default_color)
                progress_value = avg_time / max_avg_time if max_avg_time > 0 else 0
                
                progress_bar = customtkinter.CTkProgressBar(
                    row_frame,
                    width=300,
                    height=22,
                    progress_color=color,
                    fg_color="#3a3a3d"
                )
                progress_bar.pack(side="left", padx=10)
                
                # Initialize at 0 and animate to target
                progress_bar.set(0.0)
                # Calculate step size based on target (smoother for smaller values)
                step_size = max(0.01, progress_value / 50)
                animate_bar(progress_bar, 0.0, progress_value, step_size)

                # Time value label
                time_label = customtkinter.CTkLabel(
                    row_frame,
                    text=f"{avg_time:.5f}s",
                    font=time_font,
                    text_color=color
                )
                time_label.pack(side="left", padx=10)

            # Donut Chart Section
            chart_frame = customtkinter.CTkFrame(self.dashboard_container, fg_color="transparent")
            chart_frame.pack(fill="both", expand=True, pady=20)

            # Create donut chart
            fig_bg = "#2b2b2e"
            fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
            fig.patch.set_facecolor(fig_bg)
            ax.set_facecolor(fig_bg)

            # Data for pie chart
            labels = list(avg_times.index)
            sizes = list(avg_times.values)
            colors = [algo_colors.get(algo, default_color) for algo in labels]

            # Create donut with Montserrat font
            wedges, texts, autotexts = ax.pie(
                sizes,
                labels=labels,
                colors=colors,
                autopct='%1.1f%%',
                startangle=90,
                wedgeprops=dict(width=0.4, edgecolor=fig_bg),
                textprops=dict(color='white', fontsize=10, fontname='Montserrat', fontweight='bold')
            )

            # Style percentage text
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontsize(9)
                autotext.set_fontname('Montserrat')
                autotext.set_fontweight('bold')

            # Style label text
            for text in texts:
                text.set_fontname('Montserrat')
                text.set_fontweight('bold')

            # Center text with Montserrat
            total_time = sum(sizes)
            ax.text(
                0, 0,
                f"Total\n{total_time:.4f}s",
                ha='center',
                va='center',
                fontsize=16,
                fontname='Montserrat',
                color='white',
                fontweight='bold'
            )

            ax.set_title(
                "Time Distribution",
                color='white',
                fontsize=14,
                fontname='Montserrat',
                fontweight='bold',
                pad=10
            )

            fig.tight_layout()

            # Embed in Tkinter
            canvas = FigureCanvasTkAgg(fig, master=chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)

        except Exception as e:
            print(f"[update_dashboard] Error: {type(e).__name__}: {e}")

    def run_analysis(self):
        selected_sizes = [s for s, v in self.size_vars.items() if v.get()]
        if self.use_custom_size.get():
            try:
                val = int(self.custom_size_var.get().strip())
                if val > 0: 
                    selected_sizes.append(val)
            except: 
                pass
        selected_sizes = sorted(list(set(selected_sizes)))
        selected_algos = [a for a, v in self.algo_vars.items() if v.get()]

        if not selected_sizes or not selected_algos:
            messagebox.showwarning("Missing Selection", "Please select at least one size and one algorithm.")
            return

        self.run_btn.configure(state="disabled", text="Running...")
        self.progress.configure(mode="indeterminate")
        self.progress.start()
        
        self.status_lbl.configure(text="Processing algorithms...", text_color="#9575CD")
        
        thread = threading.Thread(
            target=self._run_process_in_background, 
            args=(selected_sizes, selected_algos)
        )
        thread.daemon = True 
        thread.start()

    def _run_process_in_background(self, sizes, algos):
        try:
            results = self.analyzer.run_selected_analysis(sizes, algos)
            self.after(0, self._on_analysis_complete, results, None)
        except Exception as e:
            self.after(0, self._on_analysis_complete, None, e)

    def _on_analysis_complete(self, df, error):
        self.progress.stop()
        self.progress.configure(mode="determinate") 
        self.progress.set(1) 
        
        self.run_btn.configure(state="normal", text="🚀 START ANALYSIS")
        
        if error:
            self.status_lbl.configure(text="Error occurred!", text_color="red")
            messagebox.showerror("Error", str(error))
            return
        
        if df is None or df.empty:
            self.status_lbl.configure(text="No data generated!", text_color="red")
            return
        else:
            print(f"Success! {len(df)} rows of data generated.")

        self.results_df = df
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for index, row in self.results_df.iterrows():
            self.tree.insert("", "end", values=(
                row["Algorithm"], row["Data Type"], row["Size"],
                f"{row['Time (s)']:.5f}", f"{row['Memory (KB)']:.2f}"
            ))
            
        self.status_lbl.configure(text="Analysis Complete ✓", text_color="#9575CD")
        self.tabview.set("Raw Data") 
        self.plot_graph()
        self.update_dashboard()


if __name__ == "__main__":
    app = ModernSortingApp()
    app.mainloop()