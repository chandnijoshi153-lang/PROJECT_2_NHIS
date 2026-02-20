# 🧮 Python Calculator with Tkinter GUI

**Project 2: Building a Professional Calculator Application**

Created by: **Anamika Rani** | **Vamsi - Idea Incubators**

---

## 📋 Project Overview

This project demonstrates how to build a fully functional calculator application using Python's Tkinter library. The calculator features a professional GUI with a **Matrix Green** display theme, color-coded buttons, and comprehensive error handling.

### ✨ Key Features

- ✅ **Professional GUI Interface** - Clean, modern design with color-coded buttons
- ✅ **Multi-step Expression Evaluation** - Supports complex calculations with parentheses
- ✅ **Color-Coded Button Categories** - Visual distinction between numbers, operators, and actions
- ✅ **Error Handling** - Graceful error messages for invalid inputs
- ✅ **Backspace Functionality** - Easy correction of input mistakes
- ✅ **Secure Evaluation** - Protected against code injection attacks

---

## 🎨 Color Scheme

Our calculator uses a **tech-inspired Matrix theme** with carefully selected colors:

| Component | Color Code | Purpose |
|-----------|------------|---------|
| **Display Background** | `#0D0D0D` | Near-black for high contrast |
| **Display Text** | `#00FF41` | Matrix green for readability |
| **Number Buttons** | `#34495E` | Dark slate grey |
| **Operator Buttons** | `#E67E22` | Orange for visual distinction |
| **Action Buttons** | `#E74C3C` | Red for clear/delete actions |
| **Active State** | `#00FF41` | Matrix green feedback |

### Design Rationale

1. **High Contrast Display** - Matrix green on near-black provides excellent readability
2. **Color Coding** - Different button types have distinct colors for intuitive use
3. **Professional Aesthetic** - Tech-inspired theme gives a modern, polished look
4. **Visual Feedback** - Active state changes help users understand interactions

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system
- Tkinter library (usually included with Python)

### Installation

1. **Clone or Download** this project to your local machine

2. **Verify Tkinter Installation**
   ```bash
   python -c "import tkinter; print('Tkinter is installed!')"
   ```

3. **Run the Calculator**
   ```bash
   python calculator.py
   ```

---

## 💻 Code Structure

### 1. Main Window Setup
```python
main_window = tk.Tk()
main_window.title("Anamika Rani Python Calculator")
main_window.geometry("400x530")
main_window.configure(bg="#1A1A1A")
```

Creates the main application window with title, size, and background color.

### 2. Display Entry Widget
```python
display_format = tk.Entry(
    main_window,
    font=("Arial", 20, "bold"),
    justify="right",
    fg="#00FF41",  # Matrix green
    bg="#0D0D0D",  # Near black
    relief="groove",
    bd=5,
    insertbackground="#00FF41"
)
```

Creates the calculator display with Matrix green theme.

### 3. Click Event Handler
```python
def click(event):
    text = event.widget.cget("text")
    
    if text == "=":
        # Evaluate expression
    elif text == "Clear":
        # Clear display
    elif text == "⌫":
        # Backspace
    else:
        # Append to display
```

Handles all button click events and routes them to appropriate actions.

### 4. Button Factory Function
```python
def make_button(text, r, c, colspan=1, sticky="nsew", btn_type="normal"):
    # Creates styled buttons with:
    # - Type-based colors (normal/operator/action)
    # - Grid positioning
    # - Event binding
```

Creates buttons with consistent styling and automatic color selection based on button type.

### 5. Button Layout Grid
```python
# 5 rows × 4 columns layout
# Row 1: 7 8 9 /
# Row 2: 4 5 6 *
# Row 3: 1 2 3 -
# Row 4: 0 . = +
# Row 5: ( ) ⌫ Clear
```

Standard calculator layout with additional functionality.

---

## 🔒 Security Features

### Input Validation
```python
allowed = "0123456789+-*/.() "
if any(ch not in allowed for ch in expression):
    raise ValueError("Invalid characters")
```

Only allows safe mathematical characters to prevent code injection.

### Restricted eval()
```python
result = eval(expression, {"__builtins__": None}, {})
```

Evaluates expressions in a sandboxed environment without access to built-in functions.

### Error Handling
```python
try:
    result = eval(expression, {"__builtins__": None}, {})
    # Display result
except Exception:
    display_format.insert(tk.END, "Error")
```

Catches all exceptions and displays user-friendly error messages.

---

## 🎯 Usage Examples

### Basic Arithmetic
```
Input: 2 + 3
Output: 5

Input: 10 - 4
Output: 6

Input: 7 * 8
Output: 56

Input: 15 / 3
Output: 5.0
```

### Complex Expressions
```
Input: 2 + 3 * 4
Output: 14

Input: (2 + 3) * 4
Output: 20

Input: 10 / (2 + 3)
Output: 2.0
```

### Decimal Operations
```
Input: 3.14 * 2
Output: 6.28

Input: 10.5 + 4.5
Output: 15.0
```

---

## 📚 Learning Outcomes

By completing this project, you will learn:

1. **Tkinter Basics**
   - Creating windows and widgets
   - Managing layouts with grid system
   - Configuring widget properties

2. **Event Handling**
   - Binding events to functions
   - Processing user interactions
   - Managing widget states

3. **GUI Design**
   - Applying color schemes
   - Creating professional interfaces
   - Implementing visual feedback

4. **Error Handling**
   - Using try-except blocks
   - Displaying error messages
   - Building robust applications

5. **Code Organization**
   - Creating reusable functions
   - Maintaining clean code structure
   - Following best practices

6. **Security Practices**
   - Validating user input
   - Safely evaluating expressions
   - Protecting against code injection

---

## 🔧 Customization Ideas

Want to enhance your calculator? Try these ideas:

### Color Themes
- Change color scheme to match your preference
- Create a light/dark mode toggle
- Add custom themes for different moods

### Additional Features
- **Scientific Functions**: Add sin, cos, tan, sqrt, power
- **Memory Functions**: Implement M+, M-, MR, MC
- **History**: Display calculation history
- **Keyboard Support**: Add keyboard shortcuts
- **Sound Effects**: Play sounds on button clicks
- **Animation**: Add button press animations

### Advanced Enhancements
- **Unit Converter**: Convert between units
- **Graph Plotter**: Visualize mathematical functions
- **Multi-base Support**: Binary, octal, hexadecimal
- **Currency Converter**: Real-time currency conversion
- **Programmer Mode**: Bitwise operations

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'tkinter'"

**Solution**: Install Tkinter for your Python version
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# macOS (using Homebrew)
brew install python-tk
```

### Issue: Buttons not displaying correctly

**Solution**: Check window geometry settings and ensure adequate space
```python
main_window.geometry("400x530")  # Adjust if needed
```

### Issue: Display not showing calculations

**Solution**: Verify Entry widget configuration and grid placement
```python
display_format.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")
```

---

## 📖 Technical Specifications

| Specification | Details |
|---------------|---------|
| **Language** | Python 3.x |
| **GUI Framework** | Tkinter |
| **Window Size** | 400×530 pixels |
| **Layout** | 5 rows × 4 columns grid |
| **Total Buttons** | 20 buttons |
| **Font** | Arial (display: 20pt bold, buttons: 18pt bold) |
| **Expression Evaluation** | Python eval() with security restrictions |

---

## 👥 Credits

**Created by**: Anamika Rani  
**Organization**: Idea Incubators  
**Project Lead**: Vamsi  
**Project Type**: Educational Python GUI Application  
**Date**: February 2026

---

## 📄 License

This project is created for educational purposes. Feel free to use, modify, and distribute as needed for learning.

---

## 🤝 Contributing

Have improvements or suggestions? Feel free to:
1. Fork the project
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

---

## 📞 Contact & Support

For questions, suggestions, or support:
- **Organization**: Idea Incubators
- **Project Lead**: Vamsi
- **Purpose**: Quality Control Inspection Services & AI-driven Business Excellence

---

## 🎓 Additional Resources

Want to learn more about Python GUI development?

- [Official Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [Python GUI Programming with Tkinter](https://realpython.com/python-gui-tkinter/)
- [Tkinter Tutorial](https://www.tutorialspoint.com/python/python_gui_programming.htm)

---

**Happy Coding! 🚀**

---

*This calculator project demonstrates professional GUI development practices and serves as a foundation for more complex Python applications.*
