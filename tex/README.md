# Domail LaTeX Manual Sources

This directory contains the LaTeX (`.tex`) source files for the complete single-page Domail reference manuals. Files in this directory are **not** published directly to GitHub Pages (which publishes only from [`docs/`](../docs/)).

## Structure

- `DevelopersGuide/` — Source files for the **Developer's Guide** (`DevelopersGuide.tex`, examples, references, bibliography).
- `UserInterfaceDocumentation/` — Source files for the **User Interface Manual** (`UserInterfaceDocumentation.tex` and sample data files).

## Shared Images

To avoid duplicating image assets in Git, screenshots live in:
- `docs/manuals/DevelopersGuide/Pictures/`
- `docs/manuals/UserInterfaceDocumentation/Pictures/`

Both `.tex` files configure `\graphicspath` to resolve images from those directories automatically during compilation.

## Compiled Output

Compiled HTML (and future PDF) manuals are published under [`docs/manuals/`](../docs/manuals/) and linked from the **Manuals** tab on the documentation portal:
- https://domail-io.github.io/domail/manuals/
