# Genera java-quiz-single.html (todo en un archivo)
h=open('index.html',encoding='utf8').read()
for f in ['data-hackerrank.js','data-softserve.js','data-java21.js','data-sql.js','data-senior.js','data-aws.js','data-ai200.js','data-dp300.js','data-ai103.js','data-gh600.js','data-sc900.js','data-dp600.js','data-dp600-lab.js','data-saa.js','data-ai103-pdf.js','data-ai103-cases.js','data-ai103-examples.js','data-ai103-train.js','data-testgorilla.js','data-bairesdev.js','data-santander.js','data-alkemy.js','data-hackerrank23.js','data-bairesdev-java.js','data-softserve-extra.js']:
    h=h.replace('<script src="%s"></script>'%f,'<script>\n'+open(f,encoding='utf8').read()+'\n</script>')
open('java-quiz-single.html','w',encoding='utf8').write(h)
