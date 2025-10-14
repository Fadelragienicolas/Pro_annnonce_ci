from django.contrib import admin
from .models import Annonce, Categorie

class AnnonceAdmin(admin.ModelAdmin):
    list_display = ("titre", "auteur", "valide_annonce", "date_pub")
    search_fields= ("titre", "auteur__username")
    
# Register your models here.
admin.site.register(Annonce, AnnonceAdmin)
admin.site.register(Categorie)

