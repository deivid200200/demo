from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('envios/', views.gestion_envios, name='gestion_envios'),
    path('envios/crear/', views.crear_envio, name='crear_envio'),
    path('envios/<int:envio_id>/', views.detalle_envio, name='detalle_envio'),
    path('clientes/', views.directorio_clientes, name='directorio_clientes'),
    path('configuracion/', views.configuracion, name='configuracion'),
    path('api/estadisticas/', views.api_estadisticas, name='api_estadisticas'),
]