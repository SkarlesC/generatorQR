import os 
import qrcode
import qrcode.constants
from urllib.parse import urlparse

import get_data


def obtener_titulo_desde_url(url):
    """Extrae el nombre del archivo PDF desde la URL"""
    parsed = urlparse(url)
    path = parsed.path
    titulo = os.path.splitext(os.path.basename(path))[0]
    return titulo if titulo else "qr_desconocido"

def generar_qr_con_titulo(pdf_url, carpeta="qr_codes"):
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
        print(f"📁 Carpeta '{carpeta}' creada")
    
    titulo = obtener_titulo_desde_url(pdf_url)
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )
    qr.add_data(pdf_url)
    qr.make(fit=True)
    
    nombre_archivo = f"{titulo}.png"
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    
    img = qr.make_image(fill='black', back_color='white')
    img.save(ruta_completa)
    
    print(f"✅ QR guardado: {ruta_completa}")
    return ruta_completa

# Obtener solo la URL de la tupla
resultados = get_data.fetch_urls()

print(resultados)
for item in resultados:
    pdf_url = item[1]  # URL está en el índice 1
    generar_qr_con_titulo(pdf_url)

# qr = qrcode.QRCode(
#     version=1,
#     error_correction=qrcode.constants.ERROR_CORRECT_L,
#     box_size=10,
#     border=4
# )

# qr.add_data(pdf_url)
# qr.make(fit=True)

# img = qr.make_image(fill='black', black_color='white')
# img.save ('test5.png')
# print('OK') 




























# crear una conexion a la base de datos mySQL utilizando el modulo mysql.connector
# y consultar las tablas de las urls para obtener los datos necesarios para generar los códigos QR.

# hacer que lo codigos QR se guarden en una carpeta llamada "qr_codes" dentro del directorio actual,
# y que el nombre del archivo sea el mismo que el título del PDF al que apunta la URL.