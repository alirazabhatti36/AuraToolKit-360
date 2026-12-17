with open('resume-cv-maker/index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('sticky-preview')
while pos != -1:
    if '<div' in c[pos-20:pos]:
        print("HTML STICKY PREVIEW:")
        print(c[pos-20:pos+1500].encode('ascii', errors='replace').decode('ascii'))
        break
    pos = c.find('sticky-preview', pos+20)
