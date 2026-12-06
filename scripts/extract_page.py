import fitz

pdf_file = r"Z:\HallmarkSearch\books\booklet-waffensammlung.pdf"

doc = fitz.open(pdf_file)

page = doc[0]

pix = page.get_pixmap(
    matrix=fitz.Matrix(2,2)
)

pix.save(
    r"Z:\HallmarkSearch\output\page1.jpg"
)

print("Saved page1.jpg")