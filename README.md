# smiles2svg

`smiles2svg` is a lightweight Python command-line tool that converts canonical [SMILES](https://en.wikipedia.org/wiki/Simplified_Molecular_Input_Line_Entry_System) strings into scalable 2D molecular structure diagrams in [SVG](https://en.wikipedia.org/wiki/SVG) format using [RDKit](https://www.rdkit.org/).

![Caffeine molecular structure](caffeine.svg)
*Figure 1. Caffeine structure (`CN1C=NC2=C1C(=O)N(C(=O)N2C)C`), rendered with `smiles2svg` at 160° counterclockwise rotation.*

## Features

- **Resolution-independent SVG output:** Render canonical SMILES strings to scalable SVG files with transparent backgrounds.
- **Flexible input sources:** Pass a SMILES string on the command line or read from an input file.
- **Counterclockwise 2D rotation:** Rotate structures by a specified angle in degrees.
- **Predictable output naming:** Write to a custom output path or derive the output filename from the input file.
- **Script-level styling:** Configure line thickness, font, symbol size, and atom-specific RGB colors in a dedicated section of the source script.

## Requirements

- Python >= 3.14.11
- [RDKit](https://www.rdkit.org/)

## Installation

```bash
# Clone GitHub repository
git clone https://github.com/sliwamaxi/smiles2svg.git

# Change into package directory
cd smiles2svg
```

```bash
# Conda / Mamba users
conda install -c conda-forge rdkit
```

```bash
# pip / venv users
pip install -r requirements.txt
```

## Before using

`smiles2svg` expects valid canonical SMILES inputs. You can convert non-canonical SMILES strings beforehand with [Open Babel](https://openbabel.org).

```bash
# Canonicalize a file containing a SMILES string
obabel noncanonical.smi -ocan -O canonical.smi

# Canonicalize a SMILES string to stdout (preserve stereochemistry)
obabel -:"Cn1c(=O)c2c(ncn2C)n(C)c1=O" -ocan
```

## Usage

```bash
python smiles2svg.py (-i/--input <PATH> | -s/--smiles <SMILES>) [-r/--rotate <ANGLE>] [-o/--output <PATH>]
```

Provide either an input file (`-i`/`--input`) or a SMILES string (`-s`/`--smiles`). Rotation angle (`-r`/`--rotate`, default `0` degrees) and output path (`-o`/`--output`) are optional. When using an input file without `-o`, the output filename is derived from the input file (e.g., `caffeine.smi` -> `caffeine.svg`).

Examples:

```bash
# Generate caffeine.svg from an input file
python smiles2svg.py --input caffeine.smi

# Generate an SVG from a SMILES string argument
python smiles2svg.py --smiles "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"

# Rotate the structure by 160 degrees counterclockwise
python smiles2svg.py --input caffeine.smi --rotate 160

# Write to an explicit output path
python smiles2svg.py --input caffeine.smi --output ~/new_project/new_molecule.svg
```

| Argument | Description |
| --- | --- |
| `-i/--input <PATH>` | Path to a file containing one canonical SMILES string\* |
| `-s/--smiles <SMILES>` | SMILES string passed as a command-line argument\* |
| `-r/--rotate <ANGLE>` | Counterclockwise rotation in degrees (default: `0`) |
| `-o/--output <PATH>` | Output SVG file path (default: derived from input filename) |

\*Exactly one of `-i/--input` or `-s/--smiles` is required.

### Input format

Input files must contain a single valid canonical SMILES string (trailing newline is fine, but omit comments, molecule titles, or extra metadata). The `.smi` extension is optional.

Example (`caffeine.smi`):

```text
CN1C=NC2=C1C(=O)N(C(=O)N2C)C
```

## Project Structure

The repository includes a sample `caffeine.smi` input file and a pre-generated `caffeine.svg` output used in the example above.

```text
smiles2svg/
├── smiles2svg.py
├── requirements.txt
├── README.md
├── LICENSE
├── caffeine.smi
├── caffeine.svg
└── .gitignore
```

## License

[GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html) (GPL-3.0).

## Author

**sliwamaxi**
