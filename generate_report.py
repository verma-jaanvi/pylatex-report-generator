import pandas as pd
import sys
from pylatex import (
    Document, Section, Subsection, Tabular, Figure,
    Command, NoEscape, NewPage, Package
)
from pylatex.utils import bold

# =============================
# Command-line Arguments (Bonus)
# =============================
if len(sys.argv) > 1:
    excel_file = sys.argv[1]
else:
    excel_file = "force_data.xlsx"

# =============================
# Read Excel Data
# =============================
print(f"Reading data from {excel_file}...")
df = pd.read_excel(excel_file)

x = df["x"].tolist()
shear = df["Shear force"].tolist()
moment = df["Bending Moment"].tolist()

print(f"✓ Loaded {len(x)} data points")

# =============================
# Document Setup
# =============================
doc = Document(geometry_options={"margin": "1in"})

# Required packages for advanced TikZ plotting
doc.packages.append(Package("tikz"))
doc.packages.append(Package("pgfplots"))
doc.packages.append(Package("xcolor"))
doc.preamble.append(NoEscape(r"\pgfplotsset{compat=1.18}"))
doc.preamble.append(NoEscape(r"\usetikzlibrary{patterns}"))

# =============================
# Title Page
# =============================
doc.preamble.append(
    NoEscape(
        r"""
        \title{\Huge \bfseries Shear Force and Bending Moment Analysis\\[0.5em]
               \Large Simply Supported Beam}
        """
    )
)
doc.preamble.append(Command("author", "Generated using PyLaTeX"))
doc.preamble.append(Command("date", NoEscape(r"\today")))

doc.append(NoEscape(r"\maketitle"))
doc.append(NewPage())

# =============================
# Table of Contents
# =============================
doc.append(NoEscape(r"\tableofcontents"))
doc.append(NewPage())

# =============================
# Introduction
# =============================
with doc.create(Section("Introduction")) as intro:
    intro.append(
        "This report presents a comprehensive shear force and bending moment analysis of a "
        "simply supported beam. The analysis is based on force data obtained from an Excel file "
        "and includes detailed force diagrams generated using TikZ/pgfplots for accurate "
        "engineering visualization."
    )

    with intro.create(Subsection("Beam Description")) as beam_desc:
        beam_desc.append(
            "The beam considered in this analysis is a simply supported beam, "
            "with supports provided at both ends. These supports allow free rotation but "
            "restrict vertical displacement, which is characteristic of a simply supported "
            "boundary condition commonly encountered in structural engineering applications."
        )

        with beam_desc.create(Figure(position="h!")) as fig:
            fig.add_image("beam.png", width=NoEscape("0.8\\textwidth"))
            fig.add_caption("Simply Supported Beam Configuration")

    with intro.create(Subsection("Data Source")) as data_src:
        data_src.append(
            "The force and bending moment values used in this analysis are read directly from "
            "the provided Excel file. The dataset contains position coordinates (x), shear force "
            "values, and bending moment values along the length of the beam."
        )

# =============================
# Input Data Table
# =============================
with doc.create(Section("Input Data")) as input_data:
    input_data.append(
        "The following table presents the input data extracted from the Excel file. "
        "It contains the position along the beam (x), shear force values, and bending "
        "moment values at each measurement point."
    )
    input_data.append(NoEscape(r"\vspace{1em}"))
    input_data.append(NoEscape(r"\begin{center}"))

    with input_data.create(Tabular("|c|c|c|")) as table:
        table.add_hline()
        table.add_row(
            bold("Position x (m)"),
            bold("Shear Force (kN)"),
            bold("Bending Moment (kN·m)")
        )
        table.add_hline()

        for xi, v, m in zip(x, shear, moment):
            table.add_row(f"{xi:.2f}", f"{v:.2f}", f"{m:.2f}")
            table.add_hline()

    input_data.append(NoEscape(r"\end{center}"))

# =============================
# Analysis Section
# =============================
with doc.create(Section("Analysis")) as analysis:
    analysis.append(
        "This section presents the shear force and bending moment diagrams, "
        "which are essential tools for understanding the internal forces within the beam. "
        "These diagrams are generated using TikZ/pgfplots with contour-style visualization "
        "similar to industry-standard software such as MIDAS Civil."
    )

# -------- Shear Force Diagram (Enhanced MIDAS-style) --------
with doc.create(Subsection("Shear Force Diagram")) as sfd:
    sfd.append(
        "The Shear Force Diagram (SFD) illustrates the variation of internal shear force "
        "along the beam's length. Positive values indicate upward shear, while negative "
        "values indicate downward shear. The color gradient represents the magnitude of "
        "shear force at each location."
    )
    sfd.append(NoEscape(r"\vspace{1em}"))
    
    # Calculate bounds with better margins
    ymin = min(0, min(shear)) * 1.25
    ymax = max(0, max(shear)) * 1.25
    
    patches = []
    labels = []
    
    # Generate patches for filled contour effect
    for i in range(len(x) - 1):
        x1, x2 = x[i], x[i + 1]
        v = shear[i]
        patches.append(
            f"({x1},0) ({x2},0) ({x2},{v}) ({x1},{v})"
        )
        xm = (x1 + x2) / 2
        # Better label positioning
        offset = 0.08 * (ymax - ymin)
        y_pos = v + offset if v >= 0 else v - offset
        labels.append(
            rf"\node at (axis cs:{xm},{y_pos}) [anchor={'south' if v>=0 else 'north'}, font=\footnotesize\bfseries] {{{v:.1f}}};"
        )
    
    # Auto-adjust height based on data range
    y_range = ymax - ymin
    height_cm = max(8, min(12, 6 + y_range * 0.35))
    
    sfd.append(NoEscape(rf"""
\begin{{center}}
\begin{{tikzpicture}}
\begin{{axis}}[
    width=15cm,
    height={height_cm}cm,
    xlabel={{Beam Length (m)}},
    ylabel={{Shear Force (kN)}},
    title={{\textbf{{Shear Force Diagram}}}},
    title style={{font=\Large}},
    axis lines=middle,
    xmin=0,
    xmax={x[-1]},
    ymin={ymin},
    ymax={ymax},
    enlarge y limits={{abs=0.05}},
    colormap/jet,
    colorbar,
    colorbar style={{
        ylabel={{Shear Force (kN)}},
        ylabel style={{font=\small}},
        width=0.8cm
    }},
    grid=major,
    grid style={{line width=0.3pt, draw=gray!30}},
    tick label style={{font=\small}},
    xlabel style={{font=\small\bfseries}},
    ylabel style={{font=\small\bfseries}},
    axis line style={{line width=0.8pt}}
]
\addplot [
    patch,
    patch type=rectangle,
    draw=black,
    line width=0.6pt,
    fill opacity=0.75,
    point meta=y
]
coordinates {{
{chr(10).join(patches)}
}};
{chr(10).join(labels)}
% Add zero reference line
\addplot [dashed, thick, black] coordinates {{(0,0) ({x[-1]},0)}};
\end{{axis}}
\end{{tikzpicture}}
\end{{center}}
"""))

# =============================
# New Page for Bending Moment
# =============================
doc.append(NewPage())

# -------- Bending Moment Diagram (Enhanced MIDAS-style) --------
with doc.create(Subsection("Bending Moment Diagram")) as bmd:
    bmd.append(
        "The Bending Moment Diagram (BMD) shows the variation of internal bending moment "
        "along the beam's length. The bending moment indicates how strongly the beam tends to "
        "rotate or bend at different locations. The color gradient and bar heights represent "
        "the magnitude of bending moment at each position."
    )
    bmd.append(NoEscape(r"\vspace{1em}"))
    
    ymin = min(0, min(moment)) * 1.25
    ymax = max(0, max(moment)) * 1.25
    
    patches = []
    labels = []
    
    # Compute bar width automatically from spacing
    bar_width = x[1] - x[0]
    
    # Generate all patches including endpoints
    for i in range(len(x)):
        xi = x[i]
        m = moment[i]
        # Define rectangle centered at xi
        x1 = xi - bar_width / 2
        x2 = xi + bar_width / 2
        patches.append(
            f"({x1},0) ({x2},0) ({x2},{m}) ({x1},{m})"
        )
        # Add label with better positioning
        label_offset = 0.08 * (ymax - ymin)
        y_pos = m + label_offset if m >= 0 else m - label_offset
        labels.append(
            rf"\node at (axis cs:{xi},{y_pos}) [anchor={'south' if m>=0 else 'north'}, font=\footnotesize\bfseries] {{{m:.2f}}};"
        )
    
    # Auto-adjust height
    y_range = ymax - ymin
    height_cm = max(8, min(12, 6 + y_range * 0.35))
    
    # Calculate proper x-axis range
    x_padding = bar_width * 0.4
    
    bmd.append(NoEscape(rf"""
\begin{{center}}
\begin{{tikzpicture}}
\begin{{axis}}[
    width=15cm,
    height={height_cm}cm,
    xlabel={{Beam Length (m)}},
    ylabel={{Bending Moment (kN·m)}},
    title={{\textbf{{Bending Moment Diagram}}}},
    title style={{font=\Large}},
    axis lines=middle,
    xmin={-x_padding},
    xmax={x[-1] + bar_width/2 + x_padding},
    ymin={ymin},
    ymax={ymax},
    enlarge y limits={{abs=0.05}},
    xlabel style={{at={{(axis description cs:0.5,-0.10)}}, anchor=north, font=\small\bfseries}},
    ylabel style={{font=\small\bfseries}},
    colormap/jet,
    colorbar,
    colorbar style={{
        ylabel={{Bending Moment (kN·m)}},
        ylabel style={{font=\small}},
        width=0.8cm
    }},
    grid=major,
    grid style={{line width=0.3pt, draw=gray!30}},
    tick label style={{font=\small}},
    axis line style={{line width=0.8pt}}
]
\addplot [
    patch,
    patch type=rectangle,
    draw=black,
    line width=0.6pt,
    fill opacity=0.75,
    point meta=y
]
coordinates {{
{chr(10).join(patches)}
}};
{chr(10).join(labels)}
% Add zero reference line
\addplot [dashed, thick, black] coordinates {{({-x_padding},0) ({x[-1] + bar_width/2 + x_padding},0)}};
\end{{axis}}
\end{{tikzpicture}}
\end{{center}}
"""))

# =============================
# Summary
# =============================
with doc.create(Section("Summary")) as summary:
    summary.append(
        "This report has presented a detailed analysis of shear force and bending moment "
        "distributions in a simply supported beam. The key findings are summarized below:"
    )
    summary.append(NoEscape(r"\begin{itemize}"))
    summary.append(NoEscape(rf"\item Maximum shear force: {max(abs(min(shear)), abs(max(shear))):.2f} kN"))
    summary.append(NoEscape(rf"\item Maximum bending moment: {max(moment):.2f} kN·m"))
    summary.append(NoEscape(rf"\item Beam length analyzed: {x[-1]:.2f} m"))
    summary.append(NoEscape(r"\item A Shear Force Diagram (SFD) shows how internal shear force varies along "
                           r"the length of a beam under applied loads."))
    summary.append(NoEscape(r"\item A Bending Moment Diagram (BMD) shows how bending moment varies along "
                           r"the beam and indicates regions of maximum bending stress."))
    summary.append(NoEscape(r"\end{itemize}"))
    
    summary.append(NoEscape(r"\vspace{1em}"))
    summary.append(
        "These diagrams are essential for structural design, as they help engineers "
        "determine the required beam dimensions and reinforcement to safely resist the "
        "applied loads."
    )

# =============================
# Generate PDF
# =============================
print("\nGenerating PDF report...")
try:
    doc.generate_pdf(
        "report",
        compiler="pdflatex",
        clean_tex=False,
        silent=False,
        compiler_args=["-interaction=nonstopmode"],
    )
    print("✓ PDF report generated successfully: report.pdf")
except Exception as e:
    print(f"✗ Error generating PDF: {e}")
    sys.exit(1)
