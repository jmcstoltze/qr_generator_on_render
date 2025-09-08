import os
import tempfile
from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
import qrcode
from datetime import datetime

# Create your views here.
def index(request):
    return render(request, 'qr_app/index.html')

def generar_qr(request):
    if request.method == 'POST':
        url = request.POST.get('url', '')
        color = request.POST.get('color', 'black')
        fondo = request.POST.get('fondo', 'white')

        if not url:
            return render(request, 'qr_app/index.html', {'error': 'Por favor ingrese una URL'})
        
        try:
            # Configurar el código QR
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
        
            qr.add_data(url)
            qr.make(fit=True)

            img = qr.make_image(fill_color=color, back_color=fondo)

            # Crear un archivo temporal
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:

                img.save(tmp_file.name)
                tmp_file.seek(0)

                # Preparar respuesta para descargar
                response = HttpResponse(tmp_file.read(), content_type='image/png')
                response['Content-Disposition'] = f'attachment; filename="qr_{datetime.now().strftime("%Y%m%d_&H%M%S")}.png"'

                # Eliminar el archivo temporal después de enviar la respuesta
                os.unlink(tmp_file.name)

                return response
        
        except Exception as e:
            return render(request, 'qr_app/index.html', {'error': f'Error al generar el código QR: {str(e)}'})
        
    return render(request, 'qr_app/index.html')
