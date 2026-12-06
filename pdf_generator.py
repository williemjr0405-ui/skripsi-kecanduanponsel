from fpdf import FPDF

def export_to_pdf(dataframe, nama):
    pdf = FPDF()
    pdf.add_page()
    
    # Judul
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(190, 10, txt="Laporan Histori Diagnosis IBAS", ln=True, align='C')
    
    # Sub-Judul (Nama Pengguna)
    pdf.set_font("Arial", size=12)
    pdf.cell(190, 10, txt=f"Nama Pengguna: {nama}", ln=True, align='C')
    pdf.ln(10)
    
    # Header Tabel (Hanya Tanggal & Diagnosis K-NN)
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(95, 10, "Tanggal Analisis", border=1, align='C')
    pdf.cell(95, 10, "Diagnosis K-NN", border=1, align='C')
    pdf.ln()
    
    # Isi Data Tabel
    pdf.set_font("Arial", size=11)
    for i, row in dataframe.iterrows():
        tanggal_saja = str(row['tanggal']).split(" ")[0] 
        pdf.cell(95, 10, tanggal_saja, border=1, align='C')
        pdf.cell(95, 10, str(row['hasil_knn']), border=1, align='C')
        pdf.ln()
        
    nama_file = "laporan.pdf"
    pdf.output(nama_file)
    return nama_file