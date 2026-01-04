import threading
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from analyzer import Analyzer

class ModernSortingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Algorithm Performance Analyzer Pro")
        
        # Pencereyi tam ekran başlat (Windows için)
        try:
            self.root.state('zoomed')
        except:
            self.root.geometry("1280x850") # Linux/Mac yedeği
        
        self.analyzer = Analyzer()
        self.results_df = None
        
        # Variables
        self.algo_vars = {}
        self.size_vars = {}
        self.custom_size_var = ttk.StringVar()
        self.use_custom_size = ttk.BooleanVar()
        self.dtype_var = ttk.StringVar(value="Random")

        # Main Layout
        self._build_layout()

    def _build_layout(self):
        # 1. SIDEBAR (Left Panel)
        sidebar = ttk.Frame(self.root, padding=15, bootstyle="secondary")
        sidebar.pack(side="left", fill="y")

        # Title
        title_lbl = ttk.Label(sidebar, text="⚡ ALGO ANALYZER", font=("Segoe UI", 16, "bold"), bootstyle="inverse-secondary")
        title_lbl.pack(anchor="center", pady=(10, 25))

        # --- GROUP 1: Configuration ---
        config_frame = ttk.Labelframe(sidebar, text=" Configuration ", padding=15, bootstyle="info")
        config_frame.pack(fill="x", pady=10)

        # Data Sizes
        ttk.Label(config_frame, text="Data Size (N)", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 5))
        
        target_sizes = [(1000, "1K"), (10000, "10K"), (100000, "100K")]
        size_frame = ttk.Frame(config_frame)
        size_frame.pack(fill="x")
        
        for i, (size_val, label_text) in enumerate(target_sizes):
            var = ttk.BooleanVar(value=(size_val < 100000))
            chk = ttk.Checkbutton(size_frame, text=label_text, variable=var, bootstyle="info-square-toggle")
            chk.pack(side="left", padx=5)
            self.size_vars[size_val] = var

        # Custom Input
        custom_frame = ttk.Frame(config_frame)
        custom_frame.pack(fill="x", pady=(10, 0))
        cb_custom = ttk.Checkbutton(custom_frame, text="Custom:", variable=self.use_custom_size, bootstyle="info-square-toggle")
        cb_custom.pack(side="left")
        ttk.Entry(custom_frame, textvariable=self.custom_size_var, width=8, bootstyle="dark").pack(side="right", padx=5)

        # --- GROUP 2: Algorithms ---
        algo_frame = ttk.Labelframe(sidebar, text=" Algorithms ", padding=15, bootstyle="warning")
        algo_frame.pack(fill="x", pady=15)

        algos = ["Quick Sort", "Heap Sort", "Shell Sort", "Merge Sort", "Radix Sort"]
        for algo in algos:
            var = ttk.BooleanVar(value=True)
            chk = ttk.Checkbutton(algo_frame, text=algo, variable=var, bootstyle="warning-round-toggle")
            chk.pack(anchor="w", pady=2)
            self.algo_vars[algo] = var
            
        # Info Button
        ttk.Separator(algo_frame).pack(fill="x", pady=10)
        btn_info = ttk.Button(algo_frame, text="ℹ️ Algorithm Details", bootstyle="link", command=self.show_algo_info, cursor="hand2")
        btn_info.pack(anchor="center")

        # --- GROUP 3: Actions ---
        action_frame = ttk.Frame(sidebar, padding=5)
        action_frame.pack(fill="x", pady=20, side="bottom")

        self.status_lbl = ttk.Label(action_frame, text="Ready to start", font=("Segoe UI", 9), bootstyle="inverse-secondary", anchor="center")
        self.status_lbl.pack(fill="x", pady=5)

        self.progress = ttk.Floodgauge(action_frame, bootstyle="success", font=("Segoe UI", 8), mask="{}%", value=0)
        self.progress.pack(fill="x", pady=(0, 10))

        self.run_btn = ttk.Button(action_frame, text="🚀 START ANALYSIS", command=self.run_analysis, bootstyle="success", width=20)
        self.run_btn.pack(fill="x", ipady=5)


        # 2. MAIN CONTENT (Right Panel)
        content_area = ttk.Frame(self.root, padding=15)
        content_area.pack(side="right", fill="both", expand=True)

        # Notebook
        self.notebook = ttk.Notebook(content_area, bootstyle="dark")
        self.notebook.pack(fill="both", expand=True)

        # TAB 1: Charts
        self.tab_graph = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.tab_graph, text=" 📈 Performance Charts ")

        # Control Bar
        ctrl_bar = ttk.Frame(self.tab_graph)
        ctrl_bar.pack(fill="x", pady=(0, 15))
        
        ttk.Label(ctrl_bar, text="Dataset Type:", font=("Segoe UI", 10)).pack(side="left", padx=(0, 10))
        self.dtype_combo = ttk.Combobox(ctrl_bar, textvariable=self.dtype_var, values=("Random", "Reverse Sorted", "Partially Sorted"), state="readonly", width=15, bootstyle="success")
        self.dtype_combo.pack(side="left")
        self.dtype_combo.current(0)

        # Buttons
        btn_frame = ttk.Frame(ctrl_bar)
        btn_frame.pack(side="right")
        ttk.Button(btn_frame, text="Time Analysis", command=lambda: self.plot_graph("Time (s)"), bootstyle="primary-outline").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Memory Analysis", command=lambda: self.plot_graph("Memory (KB)"), bootstyle="info-outline").pack(side="left", padx=5)

        self.graph_frame = ttk.Frame(self.tab_graph)
        self.graph_frame.pack(fill="both", expand=True)

        # TAB 2: Table
        self.tab_table = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.tab_table, text=" 📊 Raw Data ")
        
        # Table Styling
        cols = ("Algorithm", "Data Type", "Size", "Time (s)", "Memory (KB)")
        self.tree = ttk.Treeview(self.tab_table, columns=cols, show="headings", bootstyle="primary")
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
        
        scrollbar = ttk.Scrollbar(self.tab_table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def show_algo_info(self):
        """Displays Time and Space Complexity info in a popup"""
        info_text = (
            "🚀 Quick Sort:\n"
            "   • Time: O(N log N) (Avg), O(N²) (Worst)\n"
            "   • Space: O(log N)\n\n"
            "🌳 Heap Sort:\n"
            "   • Time: O(N log N) (All cases)\n"
            "   • Space: O(1) (In-place)\n\n"
            "🐚 Shell Sort:\n"
            "   • Time: O(N log N) to O(N²) (Depends on gap)\n"
            "   • Space: O(1)\n\n"
            "🤝 Merge Sort:\n"
            "   • Time: O(N log N)\n"
            "   • Space: O(N) (High memory usage)\n\n"
            "🔢 Radix Sort:\n"
            "   • Time: O(d*(N+k))\n"
            "   • Space: O(N+k)"
        )
        messagebox.showinfo("Algorithm Complexity Guide", info_text)

    def plot_graph(self, metric):
        """Grafik Çizim Fonksiyonu (Tam Ekran ve Boşluksuz Versiyon)"""
        if self.results_df is None or self.results_df.empty:
            messagebox.showwarning("No Data", "Please run the analysis first.")
            return

        # 1. Eski grafikleri temizle
        plt.close('all') 
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        selected_dtype = self.dtype_var.get()
        plot_data = self.results_df[self.results_df["Data Type"] == selected_dtype]

        if plot_data.empty:
            return

        # 2. Stil Ayarları (Dark Mode)
        plt.style.use('dark_background') 
        
        # --- DÜZELTME 1: Boyut Ayarı ---
        # Genişliği (7) artırdık ki ekrana yayılsın.
        # Yüksekliği (4) düşük tuttuk ki pencereyi aşağı doğru patlatmasın.
        fig, ax = plt.subplots(figsize=(7, 4), dpi=100)
        
        # Arka plan renklerini arayüzle birebir eşleyelim
        fig.patch.set_facecolor('#2B3E50') 
        ax.set_facecolor('#2B3E50')

        try:
            pivot_df = plot_data.pivot(index="Size", columns="Algorithm", values=metric)
            pivot_df.plot(kind='line', marker='o', markersize=8, linewidth=2.5, ax=ax, cmap="tab10")
            
            ax.set_title(f"{selected_dtype} Performance", fontsize=12, pad=15, color="white", fontweight="bold")
            ax.set_ylabel(metric, fontsize=10, color="white")
            ax.set_xlabel("Data Size (N)", fontsize=10, color="white")
            
            ax.grid(True, linestyle=':', alpha=0.3, color="white")
            ax.legend(title="Algorithms", facecolor='#4E5D6C', edgecolor='white', fontsize=9)
            
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['bottom'].set_color('white')
            ax.spines['left'].set_color('white')
            ax.tick_params(colors='white', labelsize=9)

            # --- DÜZELTME 2: Kenar Boşluklarını Alma ---
            # Grafiği çerçeveye tam oturtmak için kenar boşluklarını manuel ayarlıyoruz.
            # left=0.08 diyerek soldaki gereksiz boşluğu sildik.
            fig.subplots_adjust(left=0.08, right=0.95, top=0.9, bottom=0.15)

            canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
            canvas.draw()
            
            # expand=True ile kalan tüm alana yayılmasını sağlıyoruz
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
            # Arayüzü güncellemeye zorla
            self.graph_frame.update_idletasks()
            
        except Exception as e:
            messagebox.showerror("Graph Error", str(e))

    def run_analysis(self):
        selected_sizes = [s for s, v in self.size_vars.items() if v.get()]
        if self.use_custom_size.get():
            try:
                val = int(self.custom_size_var.get().strip())
                if val > 0: selected_sizes.append(val)
            except: pass
        selected_sizes = sorted(list(set(selected_sizes)))
        selected_algos = [a for a, v in self.algo_vars.items() if v.get()]

        if not selected_sizes or not selected_algos:
            messagebox.showwarning("Missing Selection", "Please select at least one size and one algorithm.")
            return

        self.run_btn.configure(state="disabled")
        self.progress.configure(value=0)
        self.status_lbl.config(text="Processing...", bootstyle="warning")
        self.progress.start(10) 
        
        thread = threading.Thread(target=self._run_process_in_background, args=(selected_sizes, selected_algos))
        thread.daemon = True 
        thread.start()

    def _run_process_in_background(self, sizes, algos):
        try:
            results = self.analyzer.run_selected_analysis(sizes, algos)
            self.root.after(0, self._on_analysis_complete, results, None)
        except Exception as e:
            self.root.after(0, self._on_analysis_complete, None, e)

    def _on_analysis_complete(self, df, error):
        self.progress.stop()
        self.run_btn.configure(state="normal")
        if error:
            self.status_lbl.config(text="Error!", bootstyle="danger")
            self.progress.configure(value=0)
            messagebox.showerror("Error", str(error))
            return

        self.progress.configure(value=100)
        self.results_df = df
        
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        for index, row in self.results_df.iterrows():
            self.tree.insert("", "end", values=(
                row["Algorithm"], row["Data Type"], row["Size"],
                f"{row['Time (s)']:.5f}", f"{row['Memory (KB)']:.2f}"
            ))

        self.status_lbl.config(text="Analysis Complete", bootstyle="success")
        self.notebook.select(self.tab_graph) 
        # Otomatik çizim
        self.plot_graph("Time (s)")

if __name__ == "__main__":
    app = ttk.Window(themename="superhero") 
    ModernSortingApp(app)
    app.mainloop()