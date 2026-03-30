from pypdf import PdfWriter

merger = PdfWriter()

pdfs=[]
n= int (input("Enter the number of pdfs you want to merge: "))
for i in range(n):
    pdfs.append(input(f"Enter the name of the pdf file {i+1}: "))
for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdfs.pdf")
merger.close()