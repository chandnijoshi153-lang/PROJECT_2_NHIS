import tkinter as tk

# =========================
# Main Window
# =========================
main_window = tk.Tk()
main_window.title("Kishan Viswakarma Python Calculator")
main_window.geometry("400x530")
main_window.configure(bg="#1A1A1A")  # Dark background
main_window.resizable(False, False)  # Fixed size for consistent layout

# =================================================
# Click Function (supports multi-step expressions)
# =================================================
def click(event):
    text = event.widget.cget("text")

    if text == "=":
        try:
            expression = display_format.get().strip()

            # allow only safe characters
            allowed = "0123456789+-*/.() "
            if any(ch not in allowed for ch in expression):
                raise ValueError("Invalid characters")

            result = eval(expression, {"__builtins__": None}, {})
            display_format.delete(0, tk.END)
            display_format.insert(tk.END, str(result))

        except Exception:
            display_format.delete(0, tk.END)
            display_format.insert(tk.END, "Error")

    elif text == "Clear":
        display_format.delete(0, tk.END)

    elif text == "⌫":
        current = display_format.get()
        display_format.delete(0, tk.END)
        display_format.insert(tk.END, current[:-1])

    else:
        display_format.insert(tk.END, text)

# =========================
# Display
# =========================
display_format = tk.Entry(
    main_window,
    font=("Arial", 20, "bold"),
    justify="right",
    fg="#00FF41",  # Bright matrix green
    bg="#0D0D0D",  # Almost black
    relief="groove",
    bd=5,
    insertbackground="#00FF41"  # Cursor color matches text
)
display_format.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")

# =================================
# Make columns expand equally
# =================================
for col in range(4):
    main_window.grid_columnconfigure(col, weight=1)

# =========================
# Button Style Helper
# =========================
def make_button(text, r, c, colspan=1, sticky="nsew", btn_type="normal"):
    """
    Creates a calculator button with professional styling.
    
    btn_type options:
    - "normal": Regular number/operator buttons
    - "operator": Special styling for main operators (+, -, *, /)
    - "action": Special styling for Clear and Backspace
    """
    
    # Color schemes based on button type
    if btn_type == "operator":
        fg_color = "#FFFFFF"
        bg_color = "#E67E22"  # Orange for operators
        active_fg = "#00FF41"
        active_bg = "#D35400"
    elif btn_type == "action":
        fg_color = "#FFFFFF"
        bg_color = "#E74C3C"  # Red for action buttons
        active_fg = "#00FF41"
        active_bg = "#C0392B"
    else:  # normal
        fg_color = "#FFFFFF"
        bg_color = "#34495E"  # Dark slate grey
        active_fg = "#00FF41"
        active_bg = "#2C3E50"
    
    btn = tk.Button(
        main_window,
        text=text,
        font=("Arial", 18, "bold"),
        fg=fg_color,
        bg=bg_color,
        activeforeground=active_fg,  # Correct parameter name
        activebackground=active_bg,  # FIXED: was "activebg"
        relief="raised",
        bd=5,
        height=2,
        cursor="hand2"  # Hand cursor on hover
    )
    btn.grid(row=r, column=c, columnspan=colspan, padx=5, pady=5, sticky=sticky)
    btn.bind("<Button-1>", click)
    return btn

# =========================
# Buttons Layout
# =========================

# ========================
# Row 1
# ========================
make_button("7", 1, 0)
make_button("8", 1, 1)
make_button("9", 1, 2)
make_button("/", 1, 3, btn_type="operator")

# ========================
# Row 2
# ========================
make_button("4", 2, 0)
make_button("5", 2, 1)
make_button("6", 2, 2)
make_button("*", 2, 3, btn_type="operator")

# ========================
# Row 3
# ========================
make_button("1", 3, 0)
make_button("2", 3, 1)
make_button("3", 3, 2)
make_button("-", 3, 3, btn_type="operator")

# ========================
# Row 4
# ========================
make_button("0", 4, 0)
make_button(".", 4, 1)
make_button("=", 4, 2, btn_type="operator")
make_button("+", 4, 3, btn_type="operator")

# =============================
# Row 5 (extra useful buttons)
# =============================
make_button("(", 5, 0)
make_button(")", 5, 1)
make_button("⌫", 5, 2, btn_type="action")
make_button("Clear", 5, 3, btn_type="action")

# =========================
# Run Application
# =========================
main_window.mainloop()
