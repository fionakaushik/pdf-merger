# PDF Merger 📄

A simple Python script that merges multiple PDF files into one single PDF file.

## Requirements

- Python 3.x
- pypdf library

## Installation

Install the required library using pip:
```bash
pip install pypdf
```

## How to Run
```bash
python pdf_merger.py
```

## How to Use

1. Run the script
2. Enter the number of PDFs you want to merge
3. Enter the name of each PDF file one by one
4. The merged file will be saved as **merged-pdfs.pdf** in the same folder

## Example
```
Enter the number of pdfs you want to merge: 3
Enter the name of the pdf file 1: file1.pdf
Enter the name of the pdf file 2: file2.pdf
Enter the name of the pdf file 3: file3.pdf
```
Output → `merged-pdfs.pdf`

## Note

- Make sure all PDF files are in the **same folder** as the script
- Output file is always saved as `merged-pdfs.pdf`

## Project Structure
```
pdf_merger.py   # Main script
README.md       # Project documentation
