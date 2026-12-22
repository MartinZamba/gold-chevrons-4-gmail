#! python
# -*- coding: utf-8 -*-
"""Script for obtaining and preparing icons

Author:   Martin Zamba
Since:    December 2026
License:  MIT
===============================================================================
"""

# spellchecker: ignore

# %% Imports
import builtins
import os
import pypdf

# constants
SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))
DEBUG = False
IPYTHON = getattr(builtins, "__IPYTHON__", False)


# %% ------------------------------------------------------------------------ #
# Exploration
# --------------------------------------------------------------------------- #
data_dir = os.path.join(SCRIPT_DIR, "../data")
ifp = os.path.join(data_dir, "return_labels.pdf")

reader = pypdf.PdfReader(ifp)
n_pages = len(reader.pages)

print(f"{n_pages=}")
page = reader.pages[0]

page.rotation
page.mediabox
page.cropbox





# %% ------------------------------------------------------------------------ #
# Extract text from pdf
# --------------------------------------------------------------------------- #
import pypdf

data_dir = os.path.join(SCRIPT_DIR, "data")
ifp = os.path.join(data_dir, "input.pdf")
ofp = os.path.join(data_dir, "output.txt")

reader = pypdf.PdfReader(ifp)
text = "\n".join(page.extract_text() or "" for page in reader.pages)

with open(ofp, "w", encoding="utf-8") as of:
    of.write(text)


# %% ------------------------------------------------------------------------ #
# Split long lines and respect common formatting rules
# - impl by Google AI mode
# --------------------------------------------------------------------------- #
import textwrap

data_dir = os.path.join(SCRIPT_DIR, "data")
ifp = os.path.join(data_dir, "input.txt")
ofp = os.path.join(data_dir, "output.txt")

with open(ifp, "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

wrapped_lines = []
for line in lines:
    if not line.strip():
        wrapped_lines.append("")
    else:
        wrapped = textwrap.fill(
            line,
            width=120,
            break_long_words=False,
            break_on_hyphens=True
        )
        # Fallback for single words longer than 120 characters
        final_chunks = []
        for w_line in wrapped.splitlines():
            while len(w_line) > 120:
                final_chunks.append(w_line[:119] + "-")
                w_line = w_line[119:]
            final_chunks.append(w_line)
        wrapped_lines.extend(final_chunks)

with open(ofp, "w", encoding="utf-8") as f:
    f.write("\n".join(wrapped_lines))
