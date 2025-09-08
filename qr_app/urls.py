from django.urls import path
from . import views

app_name = 'qr_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('generar/', views.generar_qr, name='generar_qr'),
]