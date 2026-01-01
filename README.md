# 📝 Explore California Feedback App (Tkinter)

A professional desktop-based feedback collection tool built with **Python** and the **Tkinter** library. This project focuses on creating a themed Graphical User Interface (GUI) with robust layout management and event handling.

---

## 🚀 Overview
Built out of curiosity to explore Python's GUI capabilities, this "Explore California" app allows users to submit reviews for the 'Desert to Sea' tour. It features custom styling to match brand aesthetics and utilizes both `pack` and `grid` geometry managers for a clean layout.

### Technical Highlights
* **Themed Widgets (ttk):** Used `ttk.Style` to override default grey backgrounds with a custom brand color (`#e1d8b9`).
* **Geometry Management:** Combined `pack()` for high-level frame containers and `grid()` for precise alignment of labels and input fields.
* **State Management:** Implemented logic to clear fields and reset the UI state after a successful submission.
* **Visual Polish:** Integrated `PhotoImage` for branding and a fixed-size window (`resizable(False, False)`) to prevent UI distortion.

---

## ✨ Features
* **Custom UI Branding:** Specific fonts (**Arial 18 Bold** for headers) and a warm color palette.
* **Smart Interaction:** * **Submit:** Prints data to the console and triggers a system-level popup message.
    * **Clear:** Instantly wipes all input fields, including the multi-line `Text` widget.
* **User Feedback:** Uses the `messagebox` module to confirm successful form submission.
* **Multi-line Inputs:** A specialized `Text` widget for long-form user comments.

---

## 🛠️ Built With
* **Python 3.x**
* **Tkinter:** The standard Python GUI toolkit.
* **ttk:** Themed Tkinter widgets for advanced styling.



