from django.contrib import admin

from .models import Evento, Inscripcion

# Register your models here.
class InscripcionInline(admin.TabularInline):
    model = Inscripcion
    extra = 0
    readonly_fields = ('usuario','cantidad','creada')


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nombre','lugar','valor','cupos','disponibles','activo')
    list_filter = ('activo', 'lugar')
    search_fields = ('nombre','lugar')
    list_editable = ('activo',)
    inlines = [InscripcionInline]

    @admin.display(description='Disponibles')
    def disponibles(self, obj):
        return obj.cupos_disponibles()


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ('usuario','cantidad','evento','creada')
    list_filter = ('evento',)
    search_fields = ('usuario__username','usuario__email', 'evento__nombre')