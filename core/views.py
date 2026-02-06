from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.db.models import Count, Sum, Q
from django.utils import timezone
from .models import Cliente, Envio, Configuracion
from datetime import timedelta

def index(request):
    # Estadísticas para el dashboard
    total_envios = Envio.objects.count()
    envios_transito = Envio.objects.filter(estado='en_transito').count()
    envios_entregados = Envio.objects.filter(estado='entregado').count()
    peso_total = Envio.objects.aggregate(total=Sum('peso'))['total'] or 0
    
    # Datos para gráfico
    hoy = timezone.now().date()
    ultimos_7_dias = [hoy - timedelta(days=i) for i in range(6, -1, -1)]
    
    envios_por_dia = []
    for dia in ultimos_7_dias:
        count = Envio.objects.filter(
            fecha_creacion__date=dia
        ).count()
        envios_por_dia.append(count)
    
    # Últimos envíos
    ultimos_envios = Envio.objects.select_related('cliente').order_by('-fecha_creacion')[:5]
    
    context = {
        'total_envios': total_envios,
        'envios_transito': envios_transito,
        'envios_entregados': envios_entregados,
        'peso_total': peso_total,
        'ultimos_envios': ultimos_envios,
        'envios_por_dia': envios_por_dia,
        'dias_semana': [dia.strftime('%a') for dia in ultimos_7_dias],
    }
    return render(request, 'core/index.html', context)

def gestion_envios(request):
    envios = Envio.objects.select_related('cliente').order_by('-fecha_creacion')
    
    # Búsqueda
    query = request.GET.get('q', '')
    if query:
        envios = envios.filter(
            Q(codigo_seguimiento__icontains=query) |
            Q(cliente__nombre__icontains=query) |
            Q(descripcion__icontains=query)
        )
    
    # Filtro por estado
    estado = request.GET.get('estado', '')
    if estado:
        envios = envios.filter(estado=estado)
    
    context = {
        'envios': envios,
        'query': query,
        'estado_seleccionado': estado,
    }
    return render(request, 'core/envios.html', context)

def directorio_clientes(request):
    clientes = Cliente.objects.all()
    
    # Búsqueda
    query = request.GET.get('q', '')
    if query:
        clientes = clientes.filter(
            Q(nombre__icontains=query) |
            Q(email__icontains=query) |
            Q(ciudad__icontains=query)
        )
    
    # Filtro por estado
    estado = request.GET.get('estado', '')
    if estado:
        clientes = clientes.filter(estado=estado)
    
    context = {
        'clientes': clientes,
        'query': query,
        'estado_seleccionado': estado,
    }
    return render(request, 'core/clientes.html', context)

def configuracion(request):
    config = Configuracion.objects.first()
    
    if request.method == 'POST':
        if not config:
            config = Configuracion()
        
        config.nombre_empresa = request.POST.get('nombre_empresa')
        config.id_fiscal = request.POST.get('id_fiscal')
        config.email_contacto = request.POST.get('email_contacto')
        config.telefono_contacto = request.POST.get('telefono_contacto')
        config.direccion_principal = request.POST.get('direccion_principal')
        config.moneda = request.POST.get('moneda', 'USD')
        config.tasa_impuesto = float(request.POST.get('tasa_impuesto', 0))
        config.save()
        
        return redirect('configuracion')
    
    context = {
        'config': config or Configuracion(),
    }
    return render(request, 'core/configuracion.html', context)

def crear_envio(request):
    if request.method == 'POST':
        # Crear nuevo envío
        codigo = f"TRK-{timezone.now().strftime('%Y%m%d')}-{Envio.objects.count() + 1:04d}"
        
        try:
            cliente = Cliente.objects.get(id=request.POST.get('cliente_id'))
            
            envio = Envio.objects.create(
                codigo_seguimiento=codigo,
                cliente=cliente,
                descripcion=request.POST.get('descripcion'),
                peso=float(request.POST.get('peso', 0)),
                alto=float(request.POST.get('alto', 0)) if request.POST.get('alto') else None,
                ancho=float(request.POST.get('ancho', 0)) if request.POST.get('ancho') else None,
                largo=float(request.POST.get('largo', 0)) if request.POST.get('largo') else None,
                direccion_origen=request.POST.get('direccion_origen'),
                direccion_destino=request.POST.get('direccion_destino'),
                estado='pendiente',
                fecha_entrega_estimada=request.POST.get('fecha_entrega_estimada')
            )
            
            return redirect('gestion_envios')
        except Cliente.DoesNotExist:
            pass
    
    clientes = Cliente.objects.all()
    return render(request, 'core/crear_envio.html', {'clientes': clientes})

def detalle_envio(request, envio_id):
    envio = get_object_or_404(Envio, id=envio_id)
    return render(request, 'core/detalle_envio.html', {'envio': envio})

def api_estadisticas(request):
    """API para obtener estadísticas en tiempo real"""
    total_envios = Envio.objects.count()
    envios_transito = Envio.objects.filter(estado='en_transito').count()
    envios_entregados = Envio.objects.filter(estado='entregado').count()
    peso_total = Envio.objects.aggregate(total=Sum('peso'))['total'] or 0
    
    return JsonResponse({
        'total_envios': total_envios,
        'envios_transito': envios_transito,
        'envios_entregados': envios_entregados,
        'peso_total': float(peso_total),
    })