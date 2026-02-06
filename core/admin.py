from django.contrib import admin
from .models import Cliente, Envio, Configuracion

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'email', 'ciudad', 'estado', 'fecha_registro']
    list_filter = ['estado', 'ciudad', 'pais']
    search_fields = ['nombre', 'email', 'ciudad']
    readonly_fields = ['fecha_registro']

@admin.register(Envio)
class EnvioAdmin(admin.ModelAdmin):
    list_display = ['codigo_seguimiento', 'cliente', 'peso_display', 'estado', 'fecha_creacion']
    list_filter = ['estado', 'fecha_creacion']
    search_fields = ['codigo_seguimiento', 'cliente__nombre']
    readonly_fields = ['fecha_creacion']
    autocomplete_fields = ['cliente']

@admin.register(Configuracion)
class ConfiguracionAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Solo permitir agregar si no existe ninguna configuración
        return not Configuracion.objects.exists()