from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='p', unit='mm', format='A4')
pdf.set_auto_page_break(auto=False,margin=0)
df = pd.read_csv("topics.csv")
for index, row in df.iterrows():
    pdf.add_page()
    # Set the header
    pdf.set_font(family="Times", style="B", size=20)
    pdf.set_text_color(254, 0, 0)
    pdf.cell(h=12, w=0, align="L", ln=1, txt=row["Topic"])
    pdf.line(10, 22, 200, 22)
    # Set the footer
    pdf.ln(265)
    pdf.set_font(family='Times', style='I', size=8)
    pdf.set_text_color(180, 180, 180)
    pdf.cell(w=0, h=10, txt=row['Topic'], align="R")
    for i in range(row["Pages"] - 1):
        pdf.add_page()
        # Set the footer
        pdf.ln(277)
        pdf.set_font(family='Times', style='I', size=8)
        pdf.set_text_color(180, 180, 180)
        pdf.cell(w=0, h=10, txt=row['Topic'], align="R")
pdf.output("Output.pdf")
