Counting all boards in an m-level rook class
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography is embedded. For a fixed PDF timestamp set SOURCE_DATE_EPOCH=1797724800.

Theorem 1 counts the members fitting inside a rectangle. The text gives the
proof with shortened padding and the column formula. The three Lean links
on page 3 cover the unrestricted class at N >= area + 1 and the two
prescribed-profile counts in Corollary 3.

Run python3 check.py with Python 3.9 or later and assertions enabled.
The program constructs every Ferrers shape of area 0 through 8. For each
m from 1 through 4 it places rooks cell by cell and groups the boards by
their complete rook counts. It compares profile multiplicities at both
N = area + 1 and N = area + 2. It also compares the number in each box
with width and height independently from zero to the area at N = ceil(area/m).
The second computation chooses distinct shifted totals one at a time,
pruning impossible row bounds and retaining multiplicities of unused roots.
