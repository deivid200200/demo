from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('vip', 'VIP'),
    ]
    
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    direccion = models.TextField()
    ciudad = models.CharField(max_length=50)
    pais = models.CharField(max_length=50)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='activo')
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-fecha_registro']
    
    def __str__(self):
        return self.nombre

class Envio(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('procesando', 'Procesando'),
        ('en_transito', 'En Tránsito'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]
    
    codigo_seguimiento = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='envios')
    descripcion = models.TextField()
    peso = models.DecimalField(max_digits=10, decimal_places=2)  # en lbs
    alto = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    ancho = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    largo = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    direccion_origen = models.TextField()
    direccion_destino = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_entrega_estimada = models.DateField()
    fecha_entrega_real = models.DateField(blank=True, null=True)
    
    class Meta:
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return f"{self.codigo_seguimiento} - {self.cliente.nombre}"
    
    def peso_display(self):
        return f"{self.peso} lbs"

class Configuracion(models.Model):
    nombre_empresa = models.CharField(max_length=200)
    id_fiscal = models.CharField(max_length=50)
    email_contacto = models.EmailField()
    telefono_contacto = models.CharField(max_length=20)
    direccion_principal = models.TextField()
    moneda = models.CharField(max_length=10, default='USD')
    tasa_impuesto = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    ultima_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = 'Configuración'
    
    def __str__(self):
        return self.nombre_empresa
    
    def save(self, *args, **kwargs):
        # Solo permitir una instancia de configuración
        if not self.pk and Configuracion.objects.exists():
            raise ValidationError('Solo puede haber una configuración')
        super().save(*args, **kwargs)