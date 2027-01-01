#!/usr/bin/env python3

import math
import argparse
from pathlib import Path
from rdkit.Geometry import Point3D
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

#====================#
# USER INPUT SECTION #
#====================#

# user-defined rgb colors per atom type as used by rdkit
ELEMENT_COLORS = {
        6:  (0.0, 0.0, 0.0),   # C - black
        8:  (1.0, 0.0, 0.0),   # O - red
        7:  (0.0, 0.0, 1.0),   # N - blue
        5:  (0.0, 0.6, 0.6),   # B - teal
        53: (1.0, 0.4, 0.7),   # I - pink
        9:  (0.5, 0.0, 0.8),   # F - purple
        }

# user-defined image settings
BOND_LINE_WIDTH:float = 5.0
FONT_SIZE:float = 2.0
ANNOTATION_FONT_SIZE:float = 2.0
IMAGE_SIZE:int = 900

#========================#
# END USER INPUT SECTION #
#========================#

def parse_args() -> argparse.Namespace():
    """Parse command-line arguments.

    Returns:
        argparse.Namespace: Parsed command-line arguments containing:

            - input (str): Path to the input SMILES file.
            - rotate (float): Counter clockwise rotation angle in degrees.
    """

    
    parser = argparse.ArgumentParser(description="Generate 2D chemical structure diagrams in SVG format from canonical SMILES strings using Python's rdkit module.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-i', '--input', help='SMILES string input file path')
    parser.add_argument('-r', '--rotate', help='Rotation angle in degrees', type=float, default=0, )
    parser.add_argument('-o', '--output', help='SVG output file path')
    group.add_argument('-s', '--smiles', help='Provide SMILES input string in double quotes', type=str)
    return parser.parse_args()


def read_smiles_file(smiles_file:str | Path) -> str:
    """Read a SMILES string from a text file.

    Args:
        smiles_file: Path to a text file containing a single SMILES string.

    Returns:
        The SMILES string with surrounding whitespace removed.
    """
    with open(smiles_file) as f:
        return f.read().strip()


def rotate_molecule_2d(mol, angle_degrees: float) -> None:
    """Rotate the 2D coordinates of an RDKit molecule.

    The rotation is applied in-place to the molecule's conformer.

    Args:
        mol: RDKit molecule containing 2D coordinates.
        angle_degrees: Counter-clockwise rotation angle in degrees.
    """
    conformer = mol.GetConformer()
    
    angle = math.radians(angle_degrees)
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    for i in range(mol.GetNumAtoms()):
        pos = conformer.GetAtomPosition(i)

        x_new = cos_a * pos.x - sin_a * pos.y
        y_new = sin_a * pos.x + cos_a * pos.y

        conformer.SetAtomPosition(i, Point3D(x_new, y_new, pos.z))


def smiles_to_svg(mol_string: str, size, rotate: float = 0) -> str:
    """Generate an SVG depiction of a molecule from a SMILES string.

    The molecule is converted from SMILES, assigned 2D coordinates,
    optionally rotated, and rendered using RDKit's SVG drawer.

    Args:
        mol_string: Input SMILES string.
        size: Width and height of the output image in pixels.
        rotation: Counter-clockwise rotation angle in degrees.

    Returns:
        SVG representation of the molecule.

    Raises:
        ValueError: If the SMILES string cannot be parsed into a molecule.
    """
    mol = Chem.MolFromSmiles(mol_string)
    if not mol:
        raise ValueError(f"Could not generate molecule from SMILES: {mol_string}")
    
    rdDepictor.Compute2DCoords(mol)

    if rotate != 0:
        rotate_molecule_2d(mol, rotate)
    
    drawer = rdMolDraw2D.MolDraw2DSVG(size, size)
    
    opts = drawer.drawOptions()
    opts.setAtomPalette(ELEMENT_COLORS)
    opts.baseFontSize = FONT_SIZE
    opts.annotationFontScale = ANNOTATION_FONT_SIZE
    opts.clearBackground = False
    opts.bondLineWidth = BOND_LINE_WIDTH
    opts.additionalAtomLabelPadding = 0.1 
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    
    return drawer.GetDrawingText() 


def write_svg(svg: str, outputfile: str | Path) -> None:
    """Write an SVG string to a file.

    Args:
        svg: SVG document as a string.
        output_file: Destination file path.
    """
    with open(outputfile, "w") as f:
        f.write(svg)
        

if __name__ == "__main__":
    
    args = parse_args()
     
    input_file = args.input
    
    if args.output:
        output_file = args.output
    else:
        output_file = Path(input_file).with_suffix(".svg")

    if args.input:
        molstring = read_smiles_file(input_file)
    else:
        molstring = args.smiles

    svg = smiles_to_svg(molstring, size=IMAGE_SIZE, rotate=args.rotate)
    
    write_svg(svg, output_file)
    print(f"Output written to {output_file}")
