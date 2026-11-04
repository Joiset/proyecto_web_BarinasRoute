
# Register your models here.
from django.contrib import admin
from .models import PuntoInteres, Parada, Linea, Variante, RutaParada, ReporteIncidente


class RutaParadaInline(admin.TabularInline):
    model = RutaParada
    extra = 1


@admin.register(PuntoInteres)
class PuntoInteresAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'descripcion', 'latitud', 'longitud')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('categoria',)


@admin.register(Parada)
class ParadaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'referencia_popular', 'latitud', 'longitud')
    search_fields = ('nombre', 'referencia_popular')


@admin.register(Linea)
class LineaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'color_hex', 'tarifa', 'activo')
    search_fields = ('codigo', 'nombre')
    list_filter = ('activo',)


@admin.register(Variante)
class VarianteAdmin(admin.ModelAdmin):
    list_display = ('linea', 'nombre', 'sentido', 'tiempo_estimado_min')
    list_filter = ('linea', 'sentido')
    inlines = [RutaParadaInline]


@admin.register(ReporteIncidente)
class ReporteIncidenteAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tipo', 'linea', 'estado', 'fecha_creacion')
    list_filter = ('tipo', 'estado', 'fecha_creacion')
    search_fields = ('titulo', 'descripcion')