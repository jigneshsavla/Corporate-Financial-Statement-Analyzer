import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ---------------------- THEME SETTINGS ---------------------- #
THEME_BG = "#0b1220"
CARD_BG = "#111c33"
SIDEBAR_BG = "#0f1a2f"
ACCENT = "#2563eb"
TEXT_COLOR = "#e5e7eb"
SUBTEXT = "#9ca3af"
SUCCESS = "#16a34a"
DANGER = "#dc2626"


class FinanceAnalyzerPro:
    def __init__(self, root):
        self.root = root
        self.root.title("FinSight Pro - Corporate Finance Analyzer")
        self.root.geometry("1280x720")
        self.root.resizable(False, False)
        self.root.configure(bg=THEME_BG)

        self.data = None
        self.forecast_df = None

        self.style_setup()

        # Start with Landing Page
        self.landing_page()

    # ---------------------- STYLING ---------------------- #
    def style_setup(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TButton",
                        font=("Segoe UI", 11, "bold"),
                        padding=10)

        style.configure("TEntry",
                        font=("Segoe UI", 11),
                        padding=8)

    # ---------------------- LANDING PAGE ---------------------- #
    def landing_page(self):
        self.clear_screen()

        container = tk.Frame(self.root, bg=THEME_BG)
        container.pack(fill="both", expand=True)

        header = tk.Frame(container, bg=THEME_BG)
        header.pack(fill="x", pady=40)

        title = tk.Label(header,
                         text="FinSight Pro",
                         font=("Segoe UI", 36, "bold"),
                         bg=THEME_BG, fg="white")
        title.pack()

        subtitle = tk.Label(header,
                            text="Corporate Finance Intelligence & Revenue Forecasting Platform",
                            font=("Segoe UI", 14),
                            bg=THEME_BG, fg=SUBTEXT)
        subtitle.pack(pady=10)

        mid_box = tk.Frame(container, bg=CARD_BG, bd=0, relief="flat")
        mid_box.pack(pady=40, ipadx=60, ipady=40)

        tk.Label(mid_box,
                 text="Professional Financial Analytics Dashboard",
                 font=("Segoe UI", 18, "bold"),
                 bg=CARD_BG, fg=TEXT_COLOR).pack(pady=10)

        tk.Label(mid_box,
                 text="Upload company financial statements (Excel) to generate\n"
                      "ratios, insights, visual trends and ML-based revenue prediction.",
                 font=("Segoe UI", 12),
                 bg=CARD_BG, fg=SUBTEXT,
                 justify="center").pack(pady=10)

        start_btn = tk.Button(mid_box,
                              text="Launch Dashboard",
                              font=("Segoe UI", 14, "bold"),
                              bg=ACCENT, fg="white",
                              padx=25, pady=12,
                              relief="flat",
                              command=self.dashboard)
        start_btn.pack(pady=25)

        footer = tk.Label(container,
                          text="Built using Python | Pandas | ML (Linear Regression) | Data Visualization",
                          font=("Segoe UI", 10),
                          bg=THEME_BG, fg=SUBTEXT)
        footer.pack(side="bottom", pady=20)

    # ---------------------- DASHBOARD PAGE ---------------------- #
    def dashboard(self):
        self.clear_screen()

        main_frame = tk.Frame(self.root, bg=THEME_BG)
        main_frame.pack(fill="both", expand=True)

        # Sidebar
        sidebar = tk.Frame(main_frame, bg=SIDEBAR_BG, width=250)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar,
                 text="FinSight Pro",
                 font=("Segoe UI", 20, "bold"),
                 bg=SIDEBAR_BG, fg="white").pack(pady=25)

        tk.Label(sidebar,
                 text="Finance Dashboard",
                 font=("Segoe UI", 11),
                 bg=SIDEBAR_BG, fg=SUBTEXT).pack(pady=5)

        tk.Button(sidebar, text="📂 Upload Excel",
                  font=("Segoe UI", 12, "bold"),
                  bg=ACCENT, fg="white",
                  relief="flat",
                  command=self.upload_file).pack(fill="x", padx=20, pady=10)

        tk.Button(sidebar, text="📈 Predict Revenue",
                  font=("Segoe UI", 12, "bold"),
                  bg=SUCCESS, fg="white",
                  relief="flat",
                  command=self.predict_revenue).pack(fill="x", padx=20, pady=10)

        tk.Button(sidebar, text="🔄 Reset Dashboard",
                  font=("Segoe UI", 12, "bold"),
                  bg=DANGER, fg="white",
                  relief="flat",
                  command=self.reset_dashboard).pack(fill="x", padx=20, pady=10)

        tk.Button(sidebar, text="⬅ Exit to Home",
                  font=("Segoe UI", 12, "bold"),
                  bg="#334155", fg="white",
                  relief="flat",
                  command=self.landing_page).pack(fill="x", padx=20, pady=10)

        tk.Label(sidebar,
                 text="\nRequired Excel Columns:\nYear, Revenue, Expenses,\nProfit, Assets, Liabilities,\nEquity, CashFlow",
                 font=("Segoe UI", 10),
                 bg=SIDEBAR_BG, fg=SUBTEXT,
                 justify="left").pack(pady=30)

        # Content Area
        self.content = tk.Frame(main_frame, bg=THEME_BG)
        self.content.pack(side="right", fill="both", expand=True)

        self.header_area()
        self.cards_area()
        self.graph_area()
        self.status_area()

    # ---------------------- HEADER ---------------------- #
    def header_area(self):
        header = tk.Frame(self.content, bg=THEME_BG)
        header.pack(fill="x", pady=20, padx=20)

        tk.Label(header,
                 text="Corporate Finance Analytics Dashboard",
                 font=("Segoe UI", 18, "bold"),
                 bg=THEME_BG, fg="white").pack(anchor="w")

        tk.Label(header,
                 text="Analyze financial performance and predict revenue growth using ML forecasting",
                 font=("Segoe UI", 11),
                 bg=THEME_BG, fg=SUBTEXT).pack(anchor="w", pady=5)

        # Forecast Years Entry
        input_frame = tk.Frame(header, bg=THEME_BG)
        input_frame.pack(anchor="w", pady=10)

        tk.Label(input_frame,
                 text="Forecast Years:",
                 font=("Segoe UI", 11, "bold"),
                 bg=THEME_BG, fg=TEXT_COLOR).grid(row=0, column=0, padx=5)

        self.forecast_year_entry = tk.Entry(input_frame, width=10, font=("Segoe UI", 11))
        self.forecast_year_entry.insert(0, "3")
        self.forecast_year_entry.grid(row=0, column=1, padx=5)

    # ---------------------- METRIC CARDS ---------------------- #
    def cards_area(self):
        self.cards_frame = tk.Frame(self.content, bg=THEME_BG)
        self.cards_frame.pack(fill="x", padx=20, pady=10)

        self.revenue_card = self.create_card(self.cards_frame, "Total Revenue", "₹0")
        self.expense_card = self.create_card(self.cards_frame, "Total Expenses", "₹0")
        self.profit_card = self.create_card(self.cards_frame, "Total Profit", "₹0")
        self.margin_card = self.create_card(self.cards_frame, "Profit Margin", "0%")

        self.revenue_card.grid(row=0, column=0, padx=10, pady=10)
        self.expense_card.grid(row=0, column=1, padx=10, pady=10)
        self.profit_card.grid(row=0, column=2, padx=10, pady=10)
        self.margin_card.grid(row=0, column=3, padx=10, pady=10)

    def create_card(self, parent, title, value):
        card = tk.Frame(parent, bg=CARD_BG, width=220, height=120)
        card.grid_propagate(False)

        tk.Label(card, text=title,
                 font=("Segoe UI", 11),
                 bg=CARD_BG, fg=SUBTEXT).pack(anchor="w", padx=15, pady=10)

        value_label = tk.Label(card, text=value,
                               font=("Segoe UI", 18, "bold"),
                               bg=CARD_BG, fg="white")
        value_label.pack(anchor="w", padx=15)

        card.value_label = value_label
        return card

    # ---------------------- GRAPH AREA ---------------------- #
    def graph_area(self):
        self.graph_frame = tk.Frame(self.content, bg=CARD_BG)
        self.graph_frame.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(self.graph_frame,
                 text="Financial Trend Analysis",
                 font=("Segoe UI", 14, "bold"),
                 bg=CARD_BG, fg="white").pack(anchor="w", padx=15, pady=10)

        self.graph_canvas_holder = tk.Frame(self.graph_frame, bg=CARD_BG)
        self.graph_canvas_holder.pack(fill="both", expand=True)

    # ---------------------- STATUS / RATIOS ---------------------- #
    def status_area(self):
        self.status_frame = tk.Frame(self.content, bg=THEME_BG)
        self.status_frame.pack(fill="x", padx=20, pady=10)

        self.status_label = tk.Label(self.status_frame,
                                     text="Status: Waiting for Excel file upload...",
                                     font=("Segoe UI", 11),
                                     bg=THEME_BG, fg=SUBTEXT)
        self.status_label.pack(anchor="w")

    # ---------------------- UPLOAD FILE ---------------------- #
    def upload_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx")])

        if not file_path:
            return

        try:
            self.data = pd.read_excel(file_path)

            required_columns = ["Year", "Revenue", "Expenses", "Profit",
                                "Assets", "Liabilities", "Equity", "CashFlow"]

            for col in required_columns:
                if col not in self.data.columns:
                    messagebox.showerror("Invalid File",
                                         f"Missing Column: {col}\n\nRequired Columns:\n{required_columns}")
                    return

            self.data = self.data.sort_values("Year")
            self.analyze_data()

            self.status_label.config(text=f"Status: File loaded successfully ({file_path.split('/')[-1]})",
                                     fg=SUCCESS)

        except Exception as e:
            messagebox.showerror("Error", f"File could not be loaded.\n\n{e}")

    # ---------------------- ANALYSIS ---------------------- #
    def analyze_data(self):
        df = self.data.copy()

        total_revenue = df["Revenue"].sum()
        total_expenses = df["Expenses"].sum()
        total_profit = df["Profit"].sum()

        profit_margin = (total_profit / total_revenue) * 100 if total_revenue != 0 else 0

        self.revenue_card.value_label.config(text=f"₹{total_revenue:,.0f}")
        self.expense_card.value_label.config(text=f"₹{total_expenses:,.0f}")
        self.profit_card.value_label.config(text=f"₹{total_profit:,.0f}")
        self.margin_card.value_label.config(text=f"{profit_margin:.2f}%")

        self.plot_financial_graph(df)

    # ---------------------- PLOT GRAPH ---------------------- #
    def plot_financial_graph(self, df):
        for widget in self.graph_canvas_holder.winfo_children():
            widget.destroy()

        fig, ax = plt.subplots(figsize=(10, 4))

        ax.plot(df["Year"], df["Revenue"], marker="o", label="Revenue")
        ax.plot(df["Year"], df["Expenses"], marker="o", label="Expenses")
        ax.plot(df["Year"], df["Profit"], marker="o", label="Profit")

        ax.set_title("Revenue vs Expenses vs Profit")
        ax.set_xlabel("Year")
        ax.set_ylabel("Amount (₹)")
        ax.grid(True)
        ax.legend()

        canvas = FigureCanvasTkAgg(fig, master=self.graph_canvas_holder)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        plt.close(fig)

    # ---------------------- ML FORECASTING ---------------------- #
    def predict_revenue(self):
        if self.data is None:
            messagebox.showwarning("No Data", "Please upload an Excel file first!")
            return

        try:
            years_to_predict = int(self.forecast_year_entry.get())

            if years_to_predict <= 0:
                messagebox.showerror("Invalid Input", "Forecast years must be greater than 0.")
                return

            df = self.data.copy()

            X = df["Year"].values.reshape(-1, 1)
            y = df["Revenue"].values.reshape(-1, 1)

            model = LinearRegression()
            model.fit(X, y)

            last_year = int(df["Year"].max())
            future_years = np.array([last_year + i for i in range(1, years_to_predict + 1)]).reshape(-1, 1)

            predicted_revenue = model.predict(future_years)

            forecast_df = pd.DataFrame({
                "Year": future_years.flatten(),
                "PredictedRevenue": predicted_revenue.flatten()
            })

            self.forecast_df = forecast_df

            self.plot_forecast_graph(df, forecast_df)

            self.status_label.config(
                text=f"Status: ML Forecast generated for next {years_to_predict} years using Linear Regression.",
                fg=SUCCESS
            )

        except Exception as e:
            messagebox.showerror("Prediction Error", f"Forecasting failed.\n\n{e}")

    def plot_forecast_graph(self, df, forecast_df):
        for widget in self.graph_canvas_holder.winfo_children():
            widget.destroy()

        fig, ax = plt.subplots(figsize=(10, 4))

        ax.plot(df["Year"], df["Revenue"], marker="o", label="Actual Revenue")
        ax.plot(forecast_df["Year"], forecast_df["PredictedRevenue"],
                marker="o", linestyle="--", label="Predicted Revenue (ML)")

        ax.set_title("Revenue Forecasting using Machine Learning (Linear Regression)")
        ax.set_xlabel("Year")
        ax.set_ylabel("Revenue (₹)")
        ax.grid(True)
        ax.legend()

        canvas = FigureCanvasTkAgg(fig, master=self.graph_canvas_holder)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        plt.close(fig)

    # ---------------------- RESET ---------------------- #
    def reset_dashboard(self):
        self.data = None
        self.forecast_df = None

        self.revenue_card.value_label.config(text="₹0")
        self.expense_card.value_label.config(text="₹0")
        self.profit_card.value_label.config(text="₹0")
        self.margin_card.value_label.config(text="0%")

        for widget in self.graph_canvas_holder.winfo_children():
            widget.destroy()

        self.status_label.config(text="Status: Dashboard reset. Upload Excel file again.", fg=SUBTEXT)

    # ---------------------- UTILITY ---------------------- #
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# ---------------------- RUN APP ---------------------- #
if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceAnalyzerPro(root)
    root.mainloop()