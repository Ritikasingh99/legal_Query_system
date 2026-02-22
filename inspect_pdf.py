import pdfplumber
path=r'c:\Users\user\Desktop\BNS.pdf'
with pdfplumber.open(path) as pdf:
    print('Pages', len(pdf.pages))
    for i,page in enumerate(pdf.pages[:3]):
        print('--- page',i)
        text=page.extract_text()
        print(text[:1000] if text else 'no text')
