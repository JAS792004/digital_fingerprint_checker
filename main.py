import customtkinter as ctk
import hashlib
from tkinter import filedialog, messagebox

# ---------------- SETTINGS ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

stored_hash = ""

# ---------------- FUNCTIONS ----------------
def generate_text_hash():
    text = text_input.get("1.0", "end").strip()
    algo = algo_var.get()

    if not text:
        messagebox.showwarning("Error", "Enter text")
        return

    h = hashlib.sha1(text.encode()).hexdigest() if algo == "SHA-1" else hashlib.sha256(text.encode()).hexdigest()

    result_box.delete("1.0", "end")
    result_box.insert("end", h)
    status_label.configure(text="✅ Text Hash Generated")


def generate_file_hash():
    filepath = filedialog.askopenfilename()
    if not filepath:
        return

    algo = algo_var.get()

    try:
        h = hashlib.sha1() if algo == "SHA-1" else hashlib.sha256()

        with open(filepath, "rb") as f:
            while chunk := f.read(1024):
                h.update(chunk)

        result_box.delete("1.0", "end")
        result_box.insert("end", h.hexdigest())
        status_label.configure(text="📁 File Hash Generated")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def compare_hash():
    h1 = compare_entry1.get().strip()
    h2 = compare_entry2.get().strip()

    if not h1 or not h2:
        messagebox.showwarning("Error", "Enter both hashes")
        return

    if h1 == h2:
        messagebox.showinfo("Result", "✅ Hashes MATCH")
    else:
        messagebox.showerror("Result", "❌ Hashes DO NOT MATCH")


def avalanche_demo():
    text = text_input.get("1.0", "end").strip()

    if not text:
        messagebox.showwarning("Error", "Enter text first")
        return

    modified = text + "1"

    h1 = hashlib.sha256(text.encode()).hexdigest()
    h2 = hashlib.sha256(modified.encode()).hexdigest()

    result_box.delete("1.0", "end")
    result_box.insert("end", f"Original:\n{h1}\n\nModified:\n{h2}")
    status_label.configure(text="⚡ Avalanche Effect Demonstrated")


def copy_hash():
    h = result_box.get("1.0", "end").strip()
    if h:
        app.clipboard_clear()
        app.clipboard_append(h)
        status_label.configure(text="📋 Hash Copied")


def save_hash():
    h = result_box.get("1.0", "end").strip()
    if not h:
        messagebox.showwarning("Error", "No hash to save")
        return

    file = filedialog.asksaveasfile(defaultextension=".txt")
    if file:
        file.write(h)
        file.close()
        status_label.configure(text="💾 Hash Saved")


def store_hash():
    global stored_hash
    stored_hash = result_box.get("1.0", "end").strip()

    if stored_hash:
        status_label.configure(text="🧠 Hash Stored")
    else:
        messagebox.showwarning("Error", "No hash to store")


def verify_file():
    global stored_hash

    if not stored_hash:
        messagebox.showwarning("Error", "No stored hash")
        return

    filepath = filedialog.askopenfilename()
    if not filepath:
        return

    algo = algo_var.get()
    h = hashlib.sha1() if algo == "SHA-1" else hashlib.sha256()

    with open(filepath, "rb") as f:
        while chunk := f.read(1024):
            h.update(chunk)

    new_hash = h.hexdigest()

    if new_hash == stored_hash:
        messagebox.showinfo("Result", "✅ File NOT Modified")
        status_label.configure(text="✅ Integrity Verified")
    else:
        messagebox.showerror("Result", "❌ File Modified")
        status_label.configure(text="⚠️ Integrity Failed")


# ---------------- UI ----------------
app = ctk.CTk()
app.title("🔐 Digital Fingerprint Generator")
app.geometry("900x750")

# Title
title = ctk.CTkLabel(app, text="🔐 Digital Fingerprint Generator",
                     font=("Arial", 26, "bold"))
title.pack(pady=15)

# Algorithm Selection
algo_var = ctk.StringVar(value="SHA-256")
algo_frame = ctk.CTkFrame(app)
algo_frame.pack(pady=10)

ctk.CTkLabel(algo_frame, text="Select Algorithm:", font=("Arial", 14)).pack(side="left", padx=10)
ctk.CTkRadioButton(algo_frame, text="SHA-1", variable=algo_var, value="SHA-1").pack(side="left", padx=10)
ctk.CTkRadioButton(algo_frame, text="SHA-256", variable=algo_var, value="SHA-256").pack(side="left", padx=10)

# Text Input
text_input = ctk.CTkTextbox(app, height=120, width=700)
text_input.pack(pady=10)

# Buttons
btn_frame = ctk.CTkFrame(app)
btn_frame.pack(pady=10)

ctk.CTkButton(btn_frame, text="Generate Text Hash", command=generate_text_hash).grid(row=0, column=0, padx=10, pady=5)
ctk.CTkButton(btn_frame, text="Generate File Hash", command=generate_file_hash).grid(row=0, column=1, padx=10, pady=5)
ctk.CTkButton(btn_frame, text="Avalanche Effect", command=avalanche_demo).grid(row=0, column=2, padx=10, pady=5)

# Output
result_box = ctk.CTkTextbox(app, height=120, width=700)
result_box.pack(pady=10)

# Extra Features
extra_frame = ctk.CTkFrame(app)
extra_frame.pack(pady=10)

ctk.CTkButton(extra_frame, text="Copy Hash", command=copy_hash).grid(row=0, column=0, padx=10)
ctk.CTkButton(extra_frame, text="Save Hash", command=save_hash).grid(row=0, column=1, padx=10)
ctk.CTkButton(extra_frame, text="Store Hash", command=store_hash).grid(row=0, column=2, padx=10)
ctk.CTkButton(extra_frame, text="Verify File", command=verify_file).grid(row=0, column=3, padx=10)

# Compare Section
compare_frame = ctk.CTkFrame(app)
compare_frame.pack(pady=15)

ctk.CTkLabel(compare_frame, text="Compare Hashes", font=("Arial", 16, "bold")).pack(pady=5)

compare_entry1 = ctk.CTkEntry(compare_frame, width=500, placeholder_text="Enter first hash")
compare_entry1.pack(pady=5)

compare_entry2 = ctk.CTkEntry(compare_frame, width=500, placeholder_text="Enter second hash")
compare_entry2.pack(pady=5)

ctk.CTkButton(compare_frame, text="Compare", command=compare_hash).pack(pady=5)

# Status Label
status_label = ctk.CTkLabel(app, text="🚀 Ready", font=("Arial", 12))
status_label.pack(pady=10)

# Run
app.mainloop()
