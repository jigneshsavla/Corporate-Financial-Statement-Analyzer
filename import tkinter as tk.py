import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import matplotlib.pyplot as plt


class FinanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Corporate Finance Analyzer")
        self.root.state("zoomed")

        # THEME COLORS
        self.bg = "#0b1220"
        self.card = "#111c33"
        self.accent = "#22d3ee"
        self.btn = "#6366f1"
        self.btn_hover = "#4f46e5"
        self.text = "white"
        self.gold = "#facc15"
        self.red = "#ef4444"

        self.root.configure(bg=self.bg)

        self.df = None

        # Create 4 Screens
        self.splash_frame = tk.Frame(root, bg=self.bg)
        self.home_frame = tk.Frame(root, bg=self.bg)
        self.dashboard_frame = tk.Frame(root, bg=self.bg)
        self.report_frame = tk.Frame(root, bg=self.bg)

        # Build Screens
        self.create_splash_screen()
        self.create_home_screen()
        self.create_dashboard_screen()
        self.create_report_screen()

        # Start with Splash
        self.splash_frame.pack(fill="both", expand=True)

        # Start animation
        self.loading_texts = ["Loading.", "Loading..", "Loading..."]
        self.loading_index = 0
        self.progress_value = 0
        self.animate_loading()

    # ================= SCREEN SWITCH =================
    def hide_all_frames(self):
        self.splash_frame.pack_forget()
        self.home_frame.pack_forget()
        self.dashboard_frame.pack_forget()
        self.report_frame.pack_forget()

    def show_home(self):
        self.hide_all_frames()
        self.home_frame.pack(fill="both", expand=True)

    def show_dashboard(self):
        self.hide_all_frames()
        self.dashboard_frame.pack(fill="both", expand=True)

    def show_report(self):
        self.hide_all_frames()
        self.report_frame.pack(fill="both", expand=True)

    # ================= BUTTON MAKER =================
    def make_button(self, parent, text, cmd, size=16, width=20):
        btn = tk.Button(parent, text=text,
                        font=("Segoe UI", size, "bold"),
                        bg=self.btn,
                        fg=self.text,
                        width=width,
                        height=2,
                        bd=0,
                        cursor="hand2",
                        command=cmd)

        btn.bind("<Enter>", lambda e: btn.config(bg=self.btn_hover))
        btn.bind("<Leave>", lambda e: btn.config(bg=self.btn))
        return btn

    # ================= LOADING ANIMATION =================
    def animate_loading(self):
        self.loading_label.config(text=self.loading_texts[self.loading_index])
        self.loading_index = (self.loading_index + 1) % len(self.loading_texts)

        if self.progress_value < 100:
            self.progress_value += 2
            self.progress_bar["value"] = self.progress_value
            self.percent_label.config(text=f"{self.progress_value}%")

            self.root.after(120, self.animate_loading)

        else:
            # LOADING COMPLETE
            self.loading_label.config(text="Loaded Successfully ✅")
            self.percent_label.config(text="100%")

            # Enable Next button also
            self.next_btn.config(state="normal", bg=self.btn)

            self.next_btn.bind("<Enter>", lambda e: self.next_btn.config(bg=self.btn_hover))
            self.next_btn.bind("<Leave>", lambda e: self.next_btn.config(bg=self.btn))

            # AUTO MOVE TO HOME AFTER 1 SECOND
            self.root.after(1000, self.show_home)

    # ================= SCREEN 1: SPLASH =================
    def create_splash_screen(self):

        tk.Label(self.splash_frame,
                 text="📊 Corporate Finance\nStatement Analyzer",
                 font=("Segoe UI", 44, "bold"),
                 fg=self.accent,
                 bg=self.bg).pack(pady=80)

        tk.Label(self.splash_frame,
                 text="Made By",
                 font=("Segoe UI", 20, "bold"),
                 fg=self.text,
                 bg=self.bg).pack(pady=20)

        tk.Label(self.splash_frame,
                 text="Lucky Yadav\nJignesh Salva\nHarsh Budhlani",
                 font=("Segoe UI", 22),
                 fg=self.gold,
                 bg=self.bg).pack(pady=10)

        tk.Label(self.splash_frame,
                 text="Project Submitted for Corporate Finance",
                 font=("Segoe UI", 14),
                 fg="#94a3b8",
                 bg=self.bg).pack(pady=15)

        # Loading Label
        self.loading_label = tk.Label(self.splash_frame,
                                      text="Loading...",
                                      font=("Segoe UI", 14, "bold"),
                                      fg="white",
                                      bg=self.bg)
        self.loading_label.pack(pady=10)

        # Progress Bar Style
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Custom.Horizontal.TProgressbar",
                        troughcolor=self.card,
                        background=self.accent,
                        thickness=22)

        # Progress Bar
        self.progress_bar = ttk.Progressbar(self.splash_frame,
                                            style="Custom.Horizontal.TProgressbar",
                                            orient="horizontal",
                                            length=500,
                                            mode="determinate")
        self.progress_bar.pack(pady=10)

        # Percentage Label
        self.percent_label = tk.Label(self.splash_frame,
                                      text="0%",
                                      font=("Segoe UI", 14, "bold"),
                                      fg=self.accent,
                                      bg=self.bg)
        self.percent_label.pack(pady=5)

        # NEXT BUTTON (DISABLED UNTIL 100%)
        self.next_btn = tk.Button(self.splash_frame,
                                  text="➡ Next",
                                  font=("Segoe UI", 18, "bold"),
                                  bg="#334155",
                                  fg="white",
                                  width=18,
                                  height=2,
                                  bd=0,
                                  cursor="hand2",
                                  state="disabled",
                                  command=self.show_home)

        self.next_btn.pack(side="bottom", pady=40)

    # ================= SCREEN 2: HOME MENU =================
    def create_home_screen(self):
        tk.Label(self.home_frame,
                 text="🏦 Finance Analyzer System",
                 font=("Segoe UI", 40, "bold"),
                 fg=self.accent,
                 bg=self.bg).pack(pady=120)

        tk.Label(self.home_frame,
                 text="Upload • Analyze • Visualize • Export",
                 font=("Segoe UI", 16),
                 fg=self.text,
                 bg=self.bg).pack(pady=10)

        card = tk.Frame(self.home_frame, bg=self.card)
        card.pack(pady=50, ipadx=80, ipady=50)

        self.make_button(card, "🚀 Start Analyzer", self.show_dashboard).pack(pady=15)
        self.make_button(card, "📑 View Report Page", self.show_report).pack(pady=15)
        self.make_button(card, "ℹ About", self.show_about).pack(pady=15)

        exit_btn = tk.Button(card, text="❌ Exit",
                             font=("Segoe UI", 16, "bold"),
                             bg=self.red, fg="white",
                             width=20, height=2,
                             bd=0, cursor="hand2",
                             command=self.root.destroy)
        exit_btn.pack(pady=15)

    def show_about(self):
        messagebox.showinfo("About",
                            "Corporate Finance Statement Analyzer\n\n"
                            "Features:\n"
                            "• Upload Excel/CSV/TXT\n"
                            "• Data Preview Table\n"
                            "• Analyze Missing Values & Duplicates\n"
                            "• Graph Visualization\n"
                            "• Export Data\n\n"
                            "Made By:\nLucky Yadav\nJignesh Salva\nHarsh Budhlani")

    # ================= SCREEN 3: DASHBOARD =================
    def create_dashboard_screen(self):
        header = tk.Frame(self.dashboard_frame, bg=self.bg)
        header.pack(fill="x", pady=20)

        tk.Label(header,
                 text="📊 Finance Dashboard",
                 font=("Segoe UI", 28, "bold"),
                 fg=self.accent,
                 bg=self.bg).pack(side="left", padx=30)

        tk.Button(header,
                  text="🏠 Home",
                  font=("Segoe UI", 12, "bold"),
                  bg=self.red,
                  fg="white",
                  command=self.show_home,
                  cursor="hand2",
                  bd=0,
                  padx=15,
                  pady=5).pack(side="right", padx=30)

        btn_frame = tk.Frame(self.dashboard_frame, bg=self.card)
        btn_frame.pack(fill="x", padx=30, pady=10)

        self.create_dash_button(btn_frame, "📂 Upload", self.upload_file)
        self.create_dash_button(btn_frame, "👁 Show Data", self.show_data)
        self.create_dash_button(btn_frame, "📑 Analyze", self.analyze_data)
        self.create_dash_button(btn_frame, "📈 Graph", self.show_graph)
        self.create_dash_button(btn_frame, "💾 Export", self.export_csv)
        self.create_dash_button(btn_frame, "🧹 Clear", self.clear_data)
        self.create_dash_button(btn_frame, "📄 Report", self.show_report)

        # TABLE
        table_frame = tk.Frame(self.dashboard_frame, bg=self.card)
        table_frame.pack(fill="both", expand=True, padx=30, pady=20)

        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview",
                        background=self.bg,
                        foreground="white",
                        rowheight=28,
                        fieldbackground=self.bg,
                        font=("Segoe UI", 10))

        style.configure("Treeview.Heading",
                        font=("Segoe UI", 11, "bold"),
                        background=self.accent,
                        foreground="black")

        style.map("Treeview", background=[("selected", self.accent)])

        self.tree = ttk.Treeview(table_frame)
        self.tree.pack(fill="both", expand=True)

        scrollbar_y = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        scrollbar_y.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar_y.set)

        scrollbar_x = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        scrollbar_x.pack(side="bottom", fill="x")
        self.tree.configure(xscrollcommand=scrollbar_x.set)

        self.status = tk.Label(self.dashboard_frame,
                               text="Status: No file uploaded",
                               font=("Segoe UI", 12, "bold"),
                               fg="white",
                               bg=self.bg)
        self.status.pack(pady=10)

    def create_dash_button(self, parent, text, cmd):
        btn = tk.Button(parent, text=text,
                        font=("Segoe UI", 12, "bold"),
                        bg=self.btn,
                        fg="white",
                        width=12,
                        bd=0,
                        cursor="hand2",
                        command=cmd)
        btn.pack(side="left", padx=10, pady=15)

        btn.bind("<Enter>", lambda e: btn.config(bg=self.btn_hover))
        btn.bind("<Leave>", lambda e: btn.config(bg=self.btn))

    # ================= SCREEN 4: REPORT PAGE =================
    def create_report_screen(self):
        tk.Label(self.report_frame,
                 text="📑 Finance Report Page",
                 font=("Segoe UI", 36, "bold"),
                 fg=self.accent,
                 bg=self.bg).pack(pady=50)

        self.report_text = tk.Text(self.report_frame,
                                   font=("Consolas", 12),
                                   bg=self.card,
                                   fg="white",
                                   width=120,
                                   height=25,
                                   bd=0)
        self.report_text.pack(pady=30)

        self.report_text.insert("1.0", "Upload file and click Analyze to generate report...\n")
        self.report_text.config(state="disabled")

        btn_frame = tk.Frame(self.report_frame, bg=self.bg)
        btn_frame.pack(pady=20)

        self.make_button(btn_frame, "🏠 Back Home", self.show_home, size=14, width=15).pack(side="left", padx=15)
        self.make_button(btn_frame, "📊 Back Dashboard", self.show_dashboard, size=14, width=18).pack(side="left", padx=15)

    # ================= FUNCTIONS =================
    def upload_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Excel Files", "*.xlsx"),
                       ("CSV Files", "*.csv"),
                       ("Text Files", "*.txt")]
        )

        if file_path:
            try:
                if file_path.endswith(".xlsx"):
                    self.df = pd.read_excel(file_path)
                elif file_path.endswith(".csv"):
                    self.df = pd.read_csv(file_path)
                else:
                    self.df = pd.read_csv(file_path, delimiter="\t")

                self.status.config(text=f"Status: Loaded {file_path.split('/')[-1]}")
                messagebox.showinfo("Success", "File uploaded successfully!")

            except Exception as e:
                messagebox.showerror("Error", str(e))

    def show_data(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Upload file first!")
            return

        self.tree.delete(*self.tree.get_children())
        self.tree["columns"] = list(self.df.columns)
        self.tree["show"] = "headings"

        for col in self.df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=160)

        for row in self.df.head(200).values:
            self.tree.insert("", "end", values=list(row))

    def analyze_data(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Upload file first!")
            return

        rows, cols = self.df.shape
        missing = self.df.isnull().sum().sum()
        duplicates = self.df.duplicated().sum()

        numeric_cols = self.df.select_dtypes(include=["number"])
        if not numeric_cols.empty:
            summary = numeric_cols.describe().to_string()
        else:
            summary = "No numeric columns found."

        report = f"""
==============================
FINANCIAL STATEMENT ANALYSIS
==============================

Total Rows: {rows}
Total Columns: {cols}
Missing Values: {missing}
Duplicate Rows: {duplicates}

------------------------------
NUMERIC SUMMARY:
------------------------------
{summary}
"""

        messagebox.showinfo("Analysis Completed", "Report Generated Successfully!")

        self.report_text.config(state="normal")
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report)
        self.report_text.config(state="disabled")

    def show_graph(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Upload file first!")
            return

        numeric = self.df.select_dtypes(include=["number"])
        if numeric.empty:
            messagebox.showerror("Error", "No numeric columns found!")
            return

        cols = numeric.columns.tolist()

        plt.figure(figsize=(10, 6))
        plt.plot(self.df[cols[0]].head(30), marker="o")
        plt.title(cols[0])
        plt.grid(True)
        plt.show()

    def export_csv(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Upload file first!")
            return

        path = filedialog.asksaveasfilename(defaultextension=".csv")
        if path:
            self.df.to_csv(path, index=False)
            messagebox.showinfo("Exported", "File saved successfully!")

    def clear_data(self):
        self.df = None
        self.tree.delete(*self.tree.get_children())
        self.status.config(text="Status: No file uploaded")

        self.report_text.config(state="normal")
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", "Upload file and click Analyze to generate report...\n")
        self.report_text.config(state="disabled")

        messagebox.showinfo("Cleared", "Data cleared successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()