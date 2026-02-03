import pandas as pd
from pylatex import (
    Document, Section, Subsection, Tabular, Figure,
    Command, NoEscape, NewPage, Package
)
from pylatex.utils import bold

# =============================
# Read Excel Data
# =============================
df = pd.read_excel("force_data.xlsx")

x = df["x"].tolist()
shear = df["Shear force"].tolist()
moment = df["Bending Moment"].tolist()

# =============================
# Document Setup
# =============================
doc = Document(geometry_options={"margin": "1in"})

doc.packages.append(Package("tikz"))
doc.packages.append(Package("pgfplots"))
doc.preamble.append(NoEscape(r"\pgfplotsset{compat=1.18}"))

# =============================
# Title Page
# =============================
doc.preamble.append(
    NoEscape(
        r"""
        \title{\Huge \bfseries Shear Force and Bending Moment Analysis}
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
        "This report presents the shear force and bending moment analysis of a "
        "simply supported beam using force data read from an Excel file."
    )

    with intro.create(Subsection("Beam Description")) as beam_desc:
        beam_desc.append(
            "The beam considered in this analysis is a simply supported beam, "
            "with supports provided at both ends allowing rotation but "
            "restricting vertical displacement."
        )

        with beam_desc.create(Figure(position="h!")) as fig:
            fig.add_image("beam.png", width=NoEscape("0.8\\textwidth"))
            fig.add_caption("Simply Supported Beam")

    with intro.create(Subsection("Data Source")) as data_src:
        data_src.append(
            "The force and bending moment values are read directly from the "
            "provided Excel file."
        )

# =============================
# Input Data Table
# =============================
with doc.create(Section("Input Data")) as input_data:
    input_data.append(NoEscape(r"\begin{center}"))

    with input_data.create(Tabular("|c|c|c|")) as table:
        table.add_hline()
        table.add_row(
            bold("x (m)"),
            bold("Shear Force (kN)"),
            bold("Bending Moment (kN·m)")
        )
        table.add_hline()

        for xi, v, m in zip(x, shear, moment):
            table.add_row(xi, v, m)
            table.add_hline()

    input_data.append(NoEscape(r"\end{center}"))

# =============================
# Analysis
# =============================
with doc.create(Section("Analysis")) as analysis:
    # -------- Shear Force Diagram (MIDAS-style) --------
    with analysis.create(Subsection("Shear Force Diagram")) as sfd:
        ymin = min(0, min(shear)) * 1.3
        ymax = max(0, max(shear)) * 1.3
        
        patches = []
        labels = []
        for i in range(len(x) - 1):
            x1, x2 = x[i], x[i + 1]
            v = shear[i]
            patches.append(
                f"({x1},0) ({x2},0) ({x2},{v}) ({x1},{v})"
            )
            xm = (x1 + x2) / 2
            labels.append(
                rf"\node at (axis cs:{xm},{v}) [anchor={'south' if v>=0 else 'north'}] {{{v}}};"
            )
        
        # Auto-adjust height based on y-range
        y_range = ymax - ymin
        height_cm = max(6, min(10, 5 + y_range * 0.3))
        
        sfd.append(NoEscape(rf"""
\begin{{center}}
\begin{{tikzpicture}}
\begin{{axis}}[
    width=16cm,
    height={height_cm}cm,
    xlabel={{Beam Length (m)}},
    ylabel={{Shear Force (kN)}},
    title={{Shear Force Diagram}},
    axis lines=middle,
    ymin={ymin},
    ymax={ymax},
    enlarge y limits={{abs=0.6}},
    colormap/jet,
    colorbar,
    colorbar style={{ylabel=Shear Force (kN)}},
    grid=major
]
\addplot [
    patch,
    patch type=rectangle,
    draw=black,
    line width=0.4pt,
    fill opacity=0.6,
    point meta=y
]
coordinates {{
{chr(10).join(patches)}
}};
{chr(10).join(labels)}
\end{{axis}}
\end{{tikzpicture}}
\end{{center}}
"""))

# Add page break before Bending Moment Diagram
doc.append(NewPage())

# -------- Bending Moment Diagram (MIDAS-style) --------
with doc.create(Section("Analysis", numbering=False)) as analysis2:
    with analysis2.create(Subsection("Bending Moment Diagram")) as bmd:
        ymin = min(0, min(moment)) * 1.3
        ymax = max(0, max(moment)) * 1.3
        
        patches = []
        labels = []
        # Compute bar width automatically from spacing
        bar_width = x[1] - x[0]
        for i in range(len(x)):  # ✅ Now includes ALL 11 entries
            xi = x[i]
            m = moment[i]
            # Define rectangle centered at xi
            x1 = xi - bar_width / 2
            x2 = xi + bar_width / 2
            patches.append(
                f"({x1},0) ({x2},0) ({x2},{m}) ({x1},{m})"
            )
            # Add label on top of bar with offset
            label_offset = (ymax - ymin) * 0.05  # 5% offset from bar top
            labels.append(
                rf"\node at (axis cs:{xi},{m + label_offset}) [anchor=south, font=\small] {{{m}}};"
            )
        
        # Auto-adjust height based on y-range with more headroom for labels
        y_range = ymax - ymin
        height_cm = max(7, min(11, 6 + y_range * 0.3))
        
        # Calculate proper x-axis range to avoid overlap
        x_padding = bar_width * 0.3
        
        bmd.append(NoEscape(rf"""
\begin{{center}}
\begin{{tikzpicture}}
\begin{{axis}}[
    width=16cm,
    height={height_cm}cm,
    xlabel={{Beam Length (m)}},
    ylabel={{Bending Moment (kN·m)}},
    title={{Bending Moment Diagram}},
    axis lines=middle,
    xmin={-x_padding},
    xmax={x[-1] + bar_width/2 + x_padding},
    ymin={ymin},
    ymax={ymax * 1.15},
    enlarge y limits={{abs=0.1}},
    xlabel style={{at={{(axis description cs:0.5,-0.12)}}, anchor=north}},
    colormap/jet,
    colorbar,
    colorbar style={{ylabel=Bending Moment (kN·m)}},
    grid=major,
    tick label style={{font=\small}}
]
\addplot [
    patch,
    patch type=rectangle,
    draw=black,
    line width=0.4pt,
    fill opacity=0.6,
    point meta=y
]
coordinates {{
{chr(10).join(patches)}
}};
{chr(10).join(labels)}
\end{{axis}}
\end{{tikzpicture}}
\end{{center}}
"""))

# =============================
# Summary
# =============================
with doc.create(Section("Summary")) as summary:
    summary.append(
        "A Shear Force Diagram (SFD) shows how internal shear force varies along "
        "the length of a beam under applied loads. "
        "A Bending Moment Diagram (BMD) shows how bending moment varies along "
        "the beam and indicates regions of maximum bending."
    )

# =============================
# Generate PDF
# =============================
doc.generate_pdf(
    "report",
    compiler="pdflatex",
    clean_tex=False,
    silent=True,
    compiler_args=["-interaction=nonstopmode"],
)