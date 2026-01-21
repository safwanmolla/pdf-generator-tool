from fpdf import FPDF
import pandas as pd
pdf = FPDF(orientation='p', unit='mm', format='A4')
df = pd.read_csv("topics.csv")
for index, row in df.iterrows():
    pdf.add_page()
    pdf.set_font(family="Times", style="B", size=20)
    pdf.set_text_color(254,0,0)
    pdf.cell(h=12, w=0,align="L", ln = 1, txt=row["Topic"])
    pdf.line(10,22,200,22)

    for i in range(row["Pages"] - 1):
        pdf.add_page()
pdf.output("Output.pdf")
