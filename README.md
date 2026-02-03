# 📄 PyLaTeX Report Generation – Shear Force & Bending Moment Analysis

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Status](https://img.shields.io/badge/Status-Complete-green.svg)]()

## 📌 Project Overview

This project generates a **professional engineering PDF report** for a **simply supported beam** using **Python and PyLaTeX**.

The report is automatically created by reading force and moment data from an **Excel spreadsheet** and rendering:
- 📄 A structured LaTeX report with professional formatting
- 🔢 Input force table as selectable LaTeX text (not images)
- 📉 **Shear Force Diagram (SFD)** using TikZ/pgfplots with MIDAS-style visualization
- 📈 **Bending Moment Diagram (BMD)** using TikZ/pgfplots with contour-style rendering
- 🌉 Embedded beam diagram image
- 📊 Statistical summary with key findings

> **Note:** All plots are **vector-based LaTeX graphics** with color gradients and professional styling, not external images or matplotlib outputs.

---

## 🎯 Objectives

- ✅ **Read Data:** Extract force data programmatically from an Excel file using pandas
- ✅ **LaTeX Tables:** Recreate the force table using the `tabular` environment with formatted decimals
- ✅ **Vector Graphics:** Generate SFD and BMD using `TikZ` and `pgfplots` with MIDAS-style contour visualization
- ✅ **Automation:** Fully automate professional PDF engineering report generation using Python
- ✅ **Command-line Support:** Accept custom Excel file paths as arguments
- ✅ **Professional Output:** Industry-standard diagrams with color gradients, legends, and proper labeling

---

## 🛠️ Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | ![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white) | Core logic and scripting |
| **Document Gen** | **PyLaTeX** | LaTeX wrapper for Python |
| **Data Handling** | **pandas** / **openpyxl** | Excel data extraction |
| **Compiler** | **MiKTeX** / **TeX Live** | Compiling `.tex` to `.pdf` |
| **Visualization** | **TikZ** / **pgfplots** | Native LaTeX vector plotting with color gradients |

---

## 📂 Project Structure
```text
Task- PyLatex report generation/
│
├── generate_report.py      # 🐍 Main Python script (Enhanced version)
├── force_data.xlsx         # 📊 Input Excel force table
├── beam.png                # 🖼️ Simply supported beam image
├── report.pdf              # 📄 Auto-generated output (after run)
├── report.tex              # 📝 Generated LaTeX source (kept for debugging)
├── report.aux              # 🔧 LaTeX auxiliary files
├── report.log              # 📋 LaTeX compilation log
├── README.md               # 📖 Project documentation (this file)
└── venv/                   # 📦 Python virtual environment (optional)
```

---

## 📊 Input Data

The script processes an Excel file (`force_data.xlsx`) containing:
* **Beam position (x)** - Position along the beam length in meters
* **Shear force values** - Internal shear forces in kN
* **Bending moment values** - Internal bending moments in kN·m

> [!IMPORTANT]  
> All data is recreated as a **text-selectable LaTeX table** with properly formatted decimal values within the report, ensuring high resolution and accessibility compared to static screenshots.

---

## 📑 Report Structure

The generated `report.pdf` follows a professional engineering format with enhanced content:

1.  **Title Page** - Professional title with subtitle
2.  **Table of Contents** - Auto-generated navigation
3.  **Introduction**
    * Comprehensive project overview
    * Beam Description (Embedded image with detailed caption)
    * Data Source explanation
4.  **Input Data** - Formatted LaTeX table with decimal precision
5.  **Analysis Section**
    * Detailed introduction to force diagrams
    * **Shear Force Diagram** (Enhanced TikZ/pgfplots with MIDAS-style rendering)
        - Color gradient visualization
        - Value labels with smart positioning
        - Professional grid and axes
        - Colorbar legend
        - Zero reference line
    * **Bending Moment Diagram** (Enhanced TikZ/pgfplots with contour-style rendering)
        - Filled bar charts with opacity
        - Color-coded magnitude representation
        - Optimized label placement
        - Professional styling matching industry standards
6.  **Summary**
    * Key statistical findings (max values, beam length)
    * Engineering significance explanation
    * Structural design implications

---

## ✨ Key Features

### 🎨 MIDAS-Style Visualization
- **Color Gradients:** Jet colormap with customizable opacity
- **Contour Effect:** Filled patches representing force distribution
- **Professional Labels:** Auto-positioned with collision avoidance
- **Reference Lines:** Dashed zero-axis for better readability
- **Legends:** Side-mounted colorbars with proper scaling

### 🔧 Advanced Functionality
- **Command-line Arguments:** `python generate_report.py [excel_file]`
- **Auto-scaling:** Diagram heights adjust based on data range
- **Smart Formatting:** Decimal precision control for all numerical values
- **Error Handling:** Comprehensive error reporting during PDF generation
- **User Feedback:** Console output for progress tracking

### 📐 Technical Excellence
- **Vector Graphics Only:** No raster images for diagrams
- **Scalable Output:** PDF maintains quality at any zoom level
- **Professional Typography:** Optimized fonts and spacing
- **Grid Styling:** Subtle major grid lines for readability
- **Axis Labels:** Bold, properly sized, with unit indicators

---

## ▶️ How to Run the Project

### ✅ Prerequisites

* **Python 3.11.x** (Recommended) or Python 3.8+
* **LaTeX Distribution:**
    * 🪟 **Windows:** [MiKTeX](https://miktex.org/) (Recommended for auto-package installation)
    * 🐧 **Linux:** TeX Live (`sudo apt install texlive-full`)
    * 🍎 **macOS:** [MacTeX](https://www.tug.org/mactex/)

### 🪟 Running on Windows (Recommended)

1.  **Install Python & MiKTeX** 
    
    Ensure Python is added to your **PATH** and MiKTeX is installed with *"Install missing packages on-the-fly"* enabled.  
    
    Verify installation:
```powershell
    python --version
    pdflatex --version
```

2.  **Setup Virtual Environment (Optional but Recommended)**
```powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
```

3.  **Install Dependencies**
```powershell
    pip install pandas pylatex openpyxl
```

4.  **Run the Script**
    
    **Default usage** (uses `force_data.xlsx`):
```powershell
    python generate_report.py
```
    
    **Custom Excel file** (bonus feature):
```powershell
    python generate_report.py custom_data.xlsx
```

5.  **Output** 
    
    Check the project directory for the generated files:
```text
    ✓ report.pdf          # Final PDF report
    ✓ report.tex          # LaTeX source (for debugging)
    ✓ report.log          # Compilation log
```

### 🐧 Running on Linux / macOS

1.  **Install LaTeX**
```bash
    # Linux (Ubuntu/Debian)
    sudo apt update
    sudo apt install texlive-full python3-pip
    
    # macOS (with Homebrew)
    brew install --cask mactex
    # OR download MacTeX from https://www.tug.org/mactex/
```

2.  **Create Virtual Environment (Optional)**
```bash
    python3 -m venv venv
    source venv/bin/activate
```

3.  **Install Python Libraries**
```bash
    pip install pandas pylatex openpyxl
```

4.  **Run the Script**
```bash
    # Default usage
    python generate_report.py
    
    # Custom Excel file
    python generate_report.py path/to/data.xlsx
```

---

## 📋 Sample Output

The script provides clear console feedback:
```text
Reading data from force_data.xlsx...
✓ Loaded 11 data points

Generating PDF report...
This is pdfTeX, Version 3.141592653-2.6-1.40.25 (MiKTeX 23.10)
...
Output written on report.pdf (6 pages, 245821 bytes).
Transcript written on report.log.

✓ PDF report generated successfully: report.pdf
```

---

## 🎯 Meeting Screening Task Requirements

| Requirement | Status | Implementation |
|------------|--------|----------------|
| Python script execution | ✅ Complete | Runs without errors, generates PDF |
| PyLaTeX usage | ✅ Complete | Sections, subsections, ToC, title page |
| Force table recreation | ✅ Complete | LaTeX tabular with formatted decimals |
| TikZ/pgfplots diagrams | ✅ Complete | Vector plots with MIDAS-style rendering |
| Clarity & professionalism | ✅ Complete | Enhanced formatting, proper spacing |
| **Bonus features** | ✅ Complete | CLI arguments, comments, unit consistency |

### Bonus Points Implemented (5%)
- ✅ **Command-line arguments:** Accept custom Excel file paths
- ✅ **Clean code style:** Comprehensive comments and docstrings
- ✅ **Unit consistency:** All values formatted with appropriate decimals
- ✅ **User feedback:** Console progress indicators and error handling

---

## ⚠️ Important Notes

* **No Matplotlib:** TikZ/pgfplots are used exclusively for vector-perfect diagrams
* **First Run:** May take 2-5 minutes as MiKTeX/TeX Live downloads required LaTeX packages
* **Internet Access:** Required during first execution to fetch LaTeX dependencies (pgfplots, tikz, xcolor)
* **Keep .tex file:** The script keeps `report.tex` file for debugging purposes (`clean_tex=False`)
* **Large Datasets:** For datasets with >20 points, diagram height auto-adjusts for readability

---

## 🐛 Troubleshooting

### Common Issues

**Issue:** `pdflatex: command not found`
```bash
# Solution: Install LaTeX distribution
# Windows: Install MiKTeX
# Linux: sudo apt install texlive-full
# macOS: Install MacTeX
```

**Issue:** Missing LaTeX packages
```bash
# Solution: Enable auto-install in MiKTeX settings
# OR manually install: tlmgr install pgfplots tikz
```

**Issue:** `ModuleNotFoundError: No module named 'pylatex'`
```bash
# Solution: Install required packages
pip install pandas pylatex openpyxl
```

**Issue:** PDF has blank diagrams
```bash
# Solution: Check LaTeX log file (report.log)
# Ensure pgfplots compatibility: \pgfplotsset{compat=1.18}
```

---

## 📊 Code Quality

- **Type Safety:** Proper error handling throughout
- **Documentation:** Inline comments explaining complex sections
- **Modularity:** Clean separation of data processing and LaTeX generation
- **Best Practices:** Follows PEP 8 Python style guidelines
- **Version Control:** Git-friendly with proper .gitignore

---

## 🔄 Future Enhancements

- [ ] Support for multiple load cases
- [ ] Interactive 3D beam visualization
- [ ] Deflection diagram generation
- [ ] Stress analysis calculations
- [ ] Export to multiple formats (HTML, Markdown)
- [ ] Web interface for non-technical users

---

## 📜 License

All screening task submissions are licensed under the **Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)**.

[![CC BY-SA 4.0](https://licensebuttons.net/l/by-sa/4.0/88x31.png)](http://creativecommons.org/licenses/by-sa/4.0/)

---

## 🙏 Acknowledgments

- **FOSSEE / Osdag Team** - For providing the screening task framework
- **PyLaTeX Community** - For excellent Python-LaTeX integration
- **TikZ/pgfplots** - For powerful vector graphics capabilities
- **MIDAS Civil** - For engineering visualization inspiration

---

## ✨ Author

Developed as part of the **FOSSEE / Osdag** screening task to demonstrate:
* 🚀 **Automation** of engineering workflows
* 🏗️ **Structural analysis** visualization with industry-standard quality
* 📄 **LaTeX-based** professional report generation
* 🐍 **Clean Python** engineering practices
* 📊 **Data processing** and visualization excellence
* 🎨 **Professional design** matching commercial software standards

---

## 📞 Contact & Support

For questions related to the screening task:
- Join the [Osdag Discord Server](https://discord.gg/osdag)
- Visit the **#screening-task-help-desk** channel
- Review the [official task documentation](link-to-pdf)

---

## 📝 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Initial | Basic report generation |
| 2.0 | Enhanced | MIDAS-style diagrams, CLI support, bonus features |

---

**⚡ Ready to generate your first report? Run `python generate_report.py` now!**
