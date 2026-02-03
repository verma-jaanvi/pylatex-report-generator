# 📄 PyLaTeX Report Generation – Shear Force & Bending Moment Analysis

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Status](https://img.shields.io/badge/Status-Complete-green.svg)]()

## 📌 Project Overview

This project generates a **professional engineering PDF report** for a **simply supported beam** using **Python and PyLaTeX**.

The report is automatically created by reading force and moment data from an **Excel spreadsheet** and rendering:
- 📄 A structured LaTeX report
- 🔢 Input force table as selectable LaTeX text (not images)
- 📉 **Shear Force Diagram (SFD)** using TikZ/pgfplots
- 📈 **Bending Moment Diagram (BMD)** using TikZ/pgfplots
- 🌉 Embedded beam diagram image

> **Note:** All plots are **vector-based LaTeX graphics**, not external images or matplotlib outputs.

---

## 🎯 Objectives

- ✅ **Read Data:** Extract force data programmatically from an Excel file.
- ✅ **LaTeX Tables:** Recreate the force table using the `tabular` environment.
- ✅ **Vector Graphics:** Generate SFD and BMD using `TikZ` and `pgfplots`.
- ✅ **Automation:** Fully automate professional PDF engineering report generation using Python.

---

## 🛠️ Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | ![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white) | Core logic and scripting |
| **Document Gen** | **PyLaTeX** | LaTeX wrapper for Python |
| **Data Handling** | **pandas** / **openpyxl** | Excel data extraction |
| **Compiler** | **MiKTeX** / **TeX Live** | Compiling `.tex` to `.pdf` |
| **Visualization** | **TikZ** / **pgfplots** | Native LaTeX vector plotting |

---

## 📂 Project Structure

```text
Task- PyLatex report generation/
│
├── generate_report.py      # 🐍 Main Python script
├── force_data.xlsx         # 📊 Input Excel force table
├── beam.png                # 🖼️ Simply supported beam image
├── report.pdf              # 📄 Auto-generated output (after run)
├── report.tex              # 📝 Generated LaTeX source
├── README.md               # 📖 Project documentation
└── venv/                   # 📦 Python virtual environment (optional)
```

## 📊 Input Data

The script processes an Excel file (`force_data.xlsx`) containing:
* **Beam position (x)**
* **Shear force values**
* **Bending moment values**

> [!IMPORTANT]  
> All data is recreated as a **text-selectable LaTeX table** within the report, ensuring high resolution and accessibility compared to static screenshots.

---

## 📑 Report Structure

The generated `report.pdf` follows a professional engineering format:

1.  **Title Page**
2.  **Table of Contents**
3.  **Introduction**
4.  **Beam Description** (Embedded image)
5.  **Data Source**
6.  **Input Data** (Formatted LaTeX table)
7.  **Analysis**
    * Shear Force Diagram (TikZ/pgfplots)
    * Bending Moment Diagram (TikZ/pgfplots)
8.  **Summary** (Explanation of SFD and BMD)

---

## ▶️ How to Run the Project

### ✅ Prerequisites

* **Python 3.11.x** (Recommended)
* **LaTeX Distribution:**
    * 🪟 **Windows:** [MiKTeX](https://miktex.org/)
    * 🐧 **Linux:** TeX Live (`sudo apt install texlive-full`)
    * 🍎 **macOS:** [MacTeX](https://www.tug.org/mactex/)

### 🪟 Running on Windows (Recommended)

1.  **Install Python & MiKTeX** Ensure Python is added to your **PATH** and MiKTeX is installed with *"Install missing packages on-the-fly"* enabled.  
    Verify installation:
    ```powershell
    pdflatex --version
    ```

2.  **Setup Virtual Environment (Optional)**
    ```powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    ```

3.  **Install Dependencies**
    ```powershell
    pip install pandas pylatex openpyxl
    ```

4.  **Run the Script**
    ```powershell
    python generate_report.py
    ```

5.  **Output** Check the project directory for the generated file:
    ```text
    report.pdf
    ```

### 🐧 Running on Linux / macOS

1.  **Install LaTeX**
    ```bash
    # Linux (Ubuntu/Debian)
    sudo apt install texlive-full   

    # macOS
    # Install MacTeX via pkg or Homebrew
    ```

2.  **Install Python Libraries & Run**
    ```bash
    pip install pandas pylatex openpyxl
    python generate_report.py
    ```

---

## ⚠️ Important Notes

* **No Matplotlib:** TikZ/pgfplots are used exclusively for vector-perfect diagrams.
* **First Run:** This may take longer as MiKTeX/TeX Live downloads required LaTeX packages.
* **Internet Access:** Required during the first execution to fetch LaTeX dependencies.

---

## 📜 License

All screening task submissions are licensed under the **Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)**.

---

## ✨ Author

Developed as part of the **FOSSEE / Osdag** screening task to demonstrate:
* 🚀 **Automation** of engineering workflows.
* 🏗️ **Structural analysis** visualization.
* 📄 **LaTeX-based** professional report generation.
* 🐍 **Clean Python** engineering practices.
