from django.contrib import admin
from .models import Hotel, Fasilitas, FotoHotel 

# Foto hotel
class FotoHotelInline(admin.TabularInline):
    model = FotoHotel
    extra = 3 


class HotelAdmin(admin.ModelAdmin):
    filter_horizontal = ('fasilitas',)
    inlines = [FotoHotelInline]

admin.site.register(Hotel, HotelAdmin)
admin.site.register(Fasilitas)