from reportlab.lib.pagesizes import mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from PIL import Image
import qrcode
from io import BytesIO
import datetime

def gerar_qrcode(texto):
    """Gera QR Code e retorna como BytesIO"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=6,
        border=1,
    )
    qr.add_data(texto)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer

def gerar_bilhete(dados):
    """Gera um bilhete em PDF com layout de impressão térmica"""
    largura = 80 * mm  # largura de papel térmico
    altura = 120 * mm  # altura aproximada
    nome_arquivo = f"bilhete_{dados['codigo']}.pdf"

    pdf = canvas.Canvas(nome_arquivo, pagesize=(largura, altura))
    y = altura - 10 * mm

    # Cabeçalho
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawCentredString(largura / 2, y, dados["embarcacao"])
    y -= 6 * mm
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(largura / 2, y, dados["empresa"])
    y -= 10 * mm

    # Informações principais
    pdf.setFont("Helvetica", 9)
    pdf.drawString(5 * mm, y, f"Embarcação: {dados['origem']}")
    y -= 5 * mm
    pdf.drawString(5 * mm, y, f"Destino: {dados['destino']}")
    y -= 5 * mm
    pdf.drawString(5 * mm, y, f"Data: {dados['data']}   Hora: {dados['hora']}")
    y -= 5 * mm
    pdf.drawString(5 * mm, y, f"Assento: {dados['assento']}")
    y -= 5 * mm
    pdf.drawString(5 * mm, y, f"Passageiro: {dados['nome']}")
    y -= 10 * mm

    # QR Code
    qr_img_buffer = gerar_qrcode(dados["codigo"])
    qr_img = Image.open(qr_img_buffer)
    pdf.drawInlineImage(qr_img, (largura - 30*mm)/2, y - 30*mm, 30*mm, 30*mm)
    y -= 35 * mm

    # Rodapé
    pdf.setFont("Helvetica", 8)
    y -= 5 * mm
    pdf.drawCentredString(largura / 2, y, "Trajetoo")
    y -= 5 * mm
    pdf.drawCentredString(largura / 2, y, datetime.datetime.now().strftime("%d/%m/%Y %H:%M"))

    pdf.showPage()
    pdf.save()

    print(f"✅ Bilhete gerado: {nome_arquivo}")

# Exemplo de uso
dados_bilhete = {
    "embarcacao": "Navio Ana Beatriz",
    "empresa": "Bruma Lines",
    "origem": "Belém (PA)",
    "destino": "Santarém (PA)",
    "data": "20/10/2025",
    "hora": "19:00",
    "assento": "Q2",
    "nome": "João Fulano",
    "codigo": "T9876ABC123",
}

gerar_bilhete(dados_bilhete)
