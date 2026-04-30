import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd


class FinancialAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Corporate Financial Statement Analyzer")
        self.root.geometry("950x650")
        self.root.config(bg="#0f172a")  # dark background

        # Title
        title = tk.Label(root, text="📊 Corporate Financial Statement Analyzer",
                         font=("Segoe UI", 24, "bold"), bg="#0f172a", fg="white")
        title.pack(pady=15)

        subtitle = tk.Label(root, text="Analyze Profit, Ratios, Graph & Save Report",
                            font=("Segoe UI", 12), bg="#0f172a", fg="#94a3b8")
        subtitle.pack()

        # Main Frame
        main_frame = tk.Frame(root, bg="#1e293b", bd=2, relief="ridge")
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Company Name & Date
        top_frame = tk.Frame(main_frame, bg="#1e293b")
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Company Name:", font=("Segoe UI", 12, "bold"),
                 bg="#1e293b", fg="white").grid(row=0, column=0, padx=10, pady=5)

        self.company_entry = tk.Entry(top_frame, font=("Segoe UI", 12), width=25, bg="#f8fafc")
        self.company_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(top_frame, text="Report Date:", font=("Segoe UI", 12, "bold"),
                 bg="#1e293b", fg="white").grid(row=0, column=2, padx=10, pady=5)

        self.date_entry = tk.Entry(top_frame, font=("Segoe UI", 12), width=20, bg="#f8fafc")
        self.date_entry.grid(row=0, column=3, padx=10, pady=5)
        self.date_entry.insert(0, datetime.now().strftime("%d-%m-%Y"))

        # Input Frame
        input_frame = tk.Frame(main_frame, bg="#1e293b")
        input_frame.pack(pady=10)

        labels = [
            "Revenue (Sales)", "Cost of Goods Sold (COGS)", "Operating Expenses",
            "Total Assets", "Total Liabilities", "Shareholder Equity",
            "Current Assets", "Current Liabilities"
        ]

        self.entries = {}

        for i, label in enumerate(labels):
            tk.Label(input_frame, text=label + ":",
                     font=("Segoe UI", 12), bg="#1e293b", fg="white").grid(row=i, column=0, padx=20, pady=7, sticky="w")

            entry = tk.Entry(input_frame, font=("Segoe UI", 12), width=28, bg="#f8fafc")
            entry.grid(row=i, column=1, padx=20, pady=7)
            self.entries[label] = entry

        # Buttons Frame
        btn_frame = tk.Frame(main_frame, bg="#1e293b")
        btn_frame.pack(pady=15)

        self.make_button(btn_frame, "📌 Analyze", "#22c55e", self.analyze).grid(row=0, column=0, padx=10)
        self.make_button(btn_frame, "📈 Graph", "#3b82f6", self.show_graph).grid(row=0, column=1, padx=10)
        self.make_button(btn_frame, "💾 Save Report", "#f59e0b", self.save_report).grid(row=0, column=2, padx=10)
        self.make_button(btn_frame, "🧹 Clear", "#ef4444", self.clear_all).grid(row=0, column=3, padx=10)

        # Output Box
        output_label = tk.Label(main_frame, text="📄 Financial Report Output",
                                font=("Segoe UI", 14, "bold"), bg="#1e293b", fg="white")
        output_label.pack(pady=5)

        self.output_box = tk.Text(main_frame, height=13, font=("Consolas", 11),
                                  bg="#0b1220", fg="lime", insertbackground="white", bd=2, relief="groove")
        self.output_box.pack(padx=15, pady=10, fill="both", expand=True)

        self.report_data = None

    # Button style function
    def make_button(self, parent, text, color, command):
        return tk.Button(parent, text=text, font=("Segoe UI", 12, "bold"),
                         bg=color, fg="white", width=14, height=1,
                         relief="flat", command=command, cursor="hand2")

    # Analyze Function
    def analyze(self):
        try:
            company = self.company_entry.get().strip()
            date = self.date_entry.get().strip()

            if company == "":
                messagebox.showwarning("Missing Info", "Please enter Company Name!")
                return

            revenue = float(self.entries["Revenue (Sales)"].get())
            cogs = float(self.entries["Cost of Goods Sold (COGS)"].get())
            op_exp = float(self.entries["Operating Expenses"].get())
            assets = float(self.entries["Total Assets"].get())
            liabilities = float(self.entries["Total Liabilities"].get())
            equity = float(self.entries["Shareholder Equity"].get())
            current_assets = float(self.entries["Current Assets"].get())
            current_liabilities = float(self.entries["Current Liabilities"].get())

            gross_profit = revenue - cogs
            net_profit = gross_profit - op_exp

            gross_margin = (gross_profit / revenue) * 100
            net_margin = (net_profit / revenue) * 100

            current_ratio = current_assets / current_liabilities
            debt_ratio = liabilities / assets
            roe = (net_profit / equity) * 100
            roa = (net_profit / assets) * 100

            if net_profit > 0:
                performance = "✅ PROFIT (Company is doing good)"
            else:
                performance = "❌ LOSS (Need improvement)"

            report = f"""
============================================================
          CORPORATE FINANCIAL STATEMENT REPORT
============================================================

Company Name  : {company}
Report Date   : {date}

-------------------- INCOME STATEMENT ----------------------

Revenue (Sales)                 : {revenue}
Cost of Goods Sold (COGS)       : {cogs}
Operating Expenses              : {op_exp}

Gross Profit                    : {gross_profit}
Net Profit                      : {net_profit}

Performance Status              : {performance}

-------------------- FINANCIAL RATIOS ----------------------

Gross Profit Margin (%)         : {gross_margin:.2f}%
Net Profit Margin (%)           : {net_margin:.2f}%

Current Ratio                   : {current_ratio:.2f}
Debt Ratio                      : {debt_ratio:.2f}

Return on Equity (ROE %)        : {roe:.2f}%
Return on Assets (ROA %)        : {roa:.2f}%

============================================================
"""

            self.output_box.delete("1.0", tk.END)
            self.output_box.insert(tk.END, report)

            self.report_data = {
                "Company": company,
                "Date": date,
                "Revenue": revenue,
                "COGS": cogs,
                "Operating Expenses": op_exp,
                "Gross Profit": gross_profit,
                "Net Profit": net_profit,
                "Gross Margin (%)": gross_margin,
                "Net Margin (%)": net_margin,
                "Current Ratio": current_ratio,
                "Debt Ratio": debt_ratio,
                "ROE (%)": roe,
                "ROA (%)": roa
            }

        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values in all fields!")

        except ZeroDivisionError:
            messagebox.showerror("Math Error", "Division by zero detected. Please check values!")

    # Graph Function
    def show_graph(self):
        if self.report_data is None:
            messagebox.showwarning("No Data", "Please analyze financial statement first!")
            return

        labels = ["Revenue", "COGS", "Operating Expenses", "Gross Profit", "Net Profit"]
        values = [
            self.report_data["Revenue"],
            self.report_data["COGS"],
            self.report_data["Operating Expenses"],
            self.report_data["Gross Profit"],
            self.report_data["Net Profit"]
        ]

        plt.figure(figsize=(8, 5))
        plt.bar(labels, values)
        plt.title("Company Financial Performance")
        plt.ylabel("Amount")
        plt.xticks(rotation=25)
        plt.tight_layout()
        plt.show()

    # Save Report Function
    def save_report(self):
        if self.report_data is None:
            messagebox.showwarning("No Report", "Analyze statement first before saving!")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                 filetypes=[("CSV File", "*.csv"), ("Text File", "*.txt")])

        if file_path:
            if file_path.endswith(".csv"):
                df = pd.DataFrame([self.report_data])
                df.to_csv(file_path, index=False)
                messagebox.showinfo("Saved", "Report saved successfully as CSV!")

            elif file_path.endswith(".txt"):
                with open(file_path, "w") as file:
                    file.write(self.output_box.get("1.0", tk.END))
                messagebox.showinfo("Saved", "Report saved successfully as TXT!")

    # Clear Function
    def clear_all(self):
        self.company_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%d-%m-%Y"))

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.output_box.delete("1.0", tk.END)
        self.report_data = None


if __name__ == "__main__":
    root = tk.Tk()
    app = FinancialAnalyzerApp(root)
    root.mainloop()
    