# smiles2svg

**smiles2svg** is a lightweight Python CLI tool that converts canonical SMILES strings into 2D molecular structure diagrams in SVG format using [RDKit](https://www.rdkit.org/).

![Caffeine molecular structure](caffeine.svg)
*Figure 1: Caffeine structure generated with smiles2svg.*

## Features

- Convert SMILES files into SVG diagrams.
- Rotate molecular structures by a specified angle.
- Customize rendering options, including dimensions, fonts, and line widths.
- Set atom-specific colors using RGB values.
- Generate resolution-independent SVG files with transparent backgrounds.
- Output filename generated from input filename

## Requirements

- Python >= 3.14.11
- [RDKit](https://www.rdkit.org/)

## Installation

```bash
git clone https://github.com/sliwamaxi/smiles2svg.git
cd smiles2svg
pip install -r requirements.txt
```

## Usage

```bash
python smiles2svg.py --input <PATH> [--rotation <ANGLE>]
```

Examples:

```bash
# Generate an SVG output file
python smiles2svg.py --input caffeine.smi

# Rotate the structure by 120 degrees
python smiles2svg.py --input caffeine.smi --rotation 120
```

| Argument           | Description                                                       |
| ------------------ | ----------------------------------------------------------------- |
| `--input PATH`     | Path to a file containing one canonical SMILES string (required). |
| `--rotation ANGLE` | Counterclockwise rotation in degrees (optional).                  |

### Input format

Each `.smi` file must contain exactly one valid canonical SMILES string, without comments or additional metadata.

Example (`caffeine.smi`):

```text
CN1C=NC2=C1C(=O)N(C(=O)N2C)C
```

## Project Structure

```text
smiles2svg/
├── smiles2svg.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## License

[GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html) (GPL-3.0).

## Author

**sliwamaxi**
