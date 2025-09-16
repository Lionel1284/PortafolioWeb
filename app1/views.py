from django.urls import path 
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpResponse, HttpResponseRedirect
from .forms import ContactForm
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.

def index(request):
    return render(request, 'index.html')



@csrf_exempt
def contact_view(request):
    if request.method == 'POST':
        try:
            # Para solicitudes AJAX con FormData
            name = request.POST.get('name')
            email = request.POST.get('email')
            subject = request.POST.get('subject')
            message = request.POST.get('message')
            
            # Debug: imprimir los datos recibidos
            print(f"Datos recibidos: {name}, {email}, {subject}, {message}")
            
        except Exception as e:
            print(f"Error obteniendo datos: {e}")
            return JsonResponse({'success': False, 'error': 'Error procesando los datos'})
        
        # Validar que todos los campos estén presentes
        if not all([name, email, subject, message]):
            print("Faltan campos requeridos")
            return JsonResponse({'success': False, 'error': 'Todos los campos son requeridos'})
        
        # Crear el mensaje completo
        full_message = f"""
        Has recibido un nuevo mensaje de contacto desde tu portafolio:
        
        Nombre: {name}
        Email: {email}
        Asunto: {subject}
        
        Mensaje:
        {message}
        """
        
        try:
            print("Intentando enviar correo...")
            print(f"From: {settings.EMAIL_HOST_USER}")
            print(f"To: {settings.EMAIL_HOST_USER}")
            
            # Enviar correo
            send_mail(
                subject=f"Mensaje de portafolio: {subject}",
                message=full_message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
            
            print("Correo principal enviado exitosamente")
            
            # También puedes enviar un correo de confirmación al usuario
            try:
                send_mail(
                    subject="Confirmación de recepción de mensaje",
                    message="Hola, hemos recibido tu mensaje. Te contactaremos pronto.\n\nGracias por contactarme.",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[email],
                    fail_silently=False,
                )
                print("Correo de confirmación enviado")
            except Exception as e:
                print(f"Error enviando correo de confirmación: {e}")
            
            return JsonResponse({'success': True})
                
        except Exception as e:
            print(f"Error completo enviando correo: {e}")
            import traceback
            traceback.print_exc()  # Esto mostrará el traceback completo
            return JsonResponse({'success': False, 'error': str(e)})
    
    # Si es una solicitud GET, mostrar el formulario
    return render(request, "index.html")

def success_view(request):
    return HttpResponse('¡Gracias por tu mensaje! Te responderé pronto.')