import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import re

class PatternRecognizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Theory of Computation - Pattern Recognizer")
        self.root.geometry("800x600")
        
        # Colors and Fonts
        self.bg_color = "#f0f0f0"
        self.root.configure(bg=self.bg_color)
        self.header_font = ("Helvetica", 16, "bold")
        self.label_font = ("Helvetica", 11)
        self.btn_font = ("Helvetica", 10, "bold")

        # Header
        header_frame = tk.Frame(root, bg="#2c3e50", pady=15)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="Pattern Recognition Engine", font=self.header_font, fg="white", bg="#2c3e50").pack()
        tk.Label(header_frame, text="CS321 Theory of Computation Project", font=("Helvetica", 10), fg="#bdc3c7", bg="#2c3e50").pack()

        # Main Container
        main_frame = tk.Frame(root, bg=self.bg_color, padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        # Input Area Controls
        controls_frame = tk.Frame(main_frame, bg=self.bg_color)
        controls_frame.pack(fill="x", pady=5)
        
        tk.Button(controls_frame, text="📂 Load Text File", command=self.load_file, font=self.btn_font, bg="#3498db", fg="white", width=20).pack(side="left", padx=5)
        tk.Button(controls_frame, text="🗑️ Clear Text", command=self.clear_text, font=self.btn_font, bg="#e74c3c", fg="white", width=15).pack(side="left", padx=5)

        # Text Input Area
        tk.Label(main_frame, text="Input Text:", font=self.label_font, bg=self.bg_color).pack(anchor="w", pady=(10, 0))
        self.text_area = scrolledtext.ScrolledText(main_frame, height=10, font=("Consolas", 10))
        self.text_area.pack(fill="x", pady=5)

        # Pattern Selection
        tk.Label(main_frame, text="Select Pattern to Search:", font=self.label_font, bg=self.bg_color).pack(anchor="w", pady=(15, 0))
        
        btn_frame = tk.Frame(main_frame, bg=self.bg_color)
        btn_frame.pack(fill="x", pady=5)

        tk.Button(btn_frame, text="📧 Find Emails", command=lambda: self.find_pattern("email"), width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
        tk.Button(btn_frame, text="📞 Find Phones", command=lambda: self.find_pattern("phone"), width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
        tk.Button(btn_frame, text="📅 Find Dates", command=lambda: self.find_pattern("date"), width=15, bg="#2ecc71", fg="white").pack(side="left", padx=5)
        
        # Custom Regex Frame
        custom_frame = tk.Frame(main_frame, bg=self.bg_color, pady=5)
        custom_frame.pack(fill="x", pady=5)
        tk.Label(custom_frame, text="Custom Regex:", bg=self.bg_color).pack(side="left")
        self.custom_regex_entry = tk.Entry(custom_frame, width=40)
        self.custom_regex_entry.pack(side="left", padx=5)
        tk.Button(custom_frame, text="🔍 Search Custom", command=lambda: self.find_pattern("custom"), bg="#9b59b6", fg="white").pack(side="left", padx=5)

        # Results Area
        tk.Label(main_frame, text="Results:", font=self.label_font, bg=self.bg_color).pack(anchor="w", pady=(15, 0))
        self.result_area = scrolledtext.ScrolledText(main_frame, height=10, font=("Consolas", 10), bg="#ecf0f1")
        self.result_area.pack(fill="both", expand=True, pady=5)

        # Status Bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        tk.Label(root, textvariable=self.status_var, bd=1, relief="sunken", anchor="w", bg="#dfe6e9").pack(side="bottom", fill="x")

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.text_area.delete("1.0", tk.END)
                    self.text_area.insert("1.0", content)
                self.status_var.set(f"Loaded: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not read file: {e}")

    def clear_text(self):
        self.text_area.delete("1.0", tk.END)
        self.result_area.delete("1.0", tk.END)
        self.status_var.set("Text cleared")

    def find_pattern(self, pattern_type):
        text = self.text_area.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter text or load a file first.")
            return

        pattern = ""
        name = ""

        if pattern_type == "email":
            pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
            name = "Emails"
        elif pattern_type == "phone":
            pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
            name = "Phone Numbers"
        elif pattern_type == "date":
            pattern = r'\b(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/\d{4}\b'
            name = "Dates"
        elif pattern_type == "custom":
            pattern = self.custom_regex_entry.get().strip()
            name = "Custom Regex"
            if not pattern:
                messagebox.showwarning("Warning", "Please enter a valid regular expression.")
                return

        try:
            matches = list(re.finditer(pattern, text))
            count = len(matches)
            
            self.result_area.delete("1.0", tk.END)
            self.result_area.insert("1.0", f"Found {count} matches for [{name}]:\n")
            self.result_area.insert("2.0", "-"*40 + "\n")
            
            for i, match in enumerate(matches, 1):
                self.result_area.insert(tk.END, f"{i}. {match.group()}\n")
            
            self.status_var.set(f"Found {count} matches.")
            
        except re.error as e:
            messagebox.showerror("Regex Error", f"Invalid Regular Expression:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PatternRecognizerApp(root)
    root.mainloop()
