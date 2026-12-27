import tkinter as tk
from tkinter import messagebox

# Initialize the main window
window = tk.Tk()
window.title("AI Language Assistant")
window.geometry("700x600")

# 1. Source Text Label & Large Text Box (for long articles)
lbl_input = tk.Label(window, text="Paste your article or text below:", font=("Arial", 11, "bold"))
lbl_input.pack(anchor="w", padx=20, pady=(15, 5))

text_input = tk.Text(window, height=10, wrap="word", font=("Arial", 10))
text_input.pack(fill="x", padx=20, pady=5)


# Function to handle the translation click
def handle_translation():
    user_text = text_input.get("1.0", "end-1c").strip()
    if not user_text:
        messagebox.showwarning("Warning", "Please enter some text to translate!")
        return

    # Clear previous result and show a sample output (we will hook up your DeepL function next!)
    text_output.delete("1.0", "end")
    text_output.insert("1.0", f"Translating:\n{user_text}")


# 2. Translate Button
btn_translate = tk.Button(
    window,
    text="Translate Text",
    command=handle_translation,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=10,
    pady=5,
)
btn_translate.pack(pady=10)


# 3. Output Text Label & Result Box
lbl_output = tk.Label(window, text="Translation Result:", font=("Arial", 11, "bold"))
lbl_output.pack(anchor="w", padx=20, pady=(10, 5))

text_output = tk.Text(window, height=10, wrap="word", font=("Arial", 10), bg="#f4f4f4")
text_output.pack(fill="x", padx=20, pady=5)

# Start the application loop
window.mainloop()
