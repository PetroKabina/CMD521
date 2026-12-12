from argparse import ArgumentParser
from pypdf import PdfReader, PdfWriter
from pdf2image import convert_from_path
from pyzbar.pyzbar import decode, ZBarSymbol

parser = ArgumentParser(
	  prog='python3 ./splitpdf.py',
          description='Split PDF on multiple files with barcodes delimiter',
          epilog='please donate :)')

parser.add_argument('filename')
args = parser.parse_args()

sourcePDF = args.filename

images = convert_from_path(sourcePDF)
totalPages = len(images)
decodedList = []
barcodePages = []
barcodes = []

for i in range(len(images)):
	if decode(images[i]) != []:
		barcodePages.append(i)
		barcodes.append(decode(images[i]))

# print(barcodePages)

for bPage in range(len(barcodePages)):
    writer = PdfWriter()
    filename = barcodes[bPage][0].data.decode("utf-8", errors="ignore") + '.pdf'
    startPage = barcodePages[bPage]
    endPage = barcodePages[bPage+1] - 1 if bPage < len(barcodePages) - 1 else totalPages
    print(f'Creating separate document for pages {startPage+1} - {endPage+1}, document name: {filename}')
    writer.append(sourcePDF, (startPage, endPage))
    with open(filename, 'wb') as f:
        writer.write(f)
