from django.contrib import admin
from .models import Categorie, Parfum, Commande

# Configuration de l'affichage des commandes
@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    # Les colonnes que tu vas voir dans la liste
    list_display = ['id', 'nom_complet', 'total', 'status', 'paye', 'date_creation']
    # Les colonnes que tu peux modifier directement sans ouvrir la commande
    list_editable = ['status', 'paye']
    # Filtres sur le côté pour trier par date ou statut
    list_filter = ['status', 'paye', 'date_creation']
    # Barre de recherche pour trouver un client par nom ou email
    search_fields = ['nom_complet', 'email']

# Enregistrement simple pour les autres
admin.site.register(Categorie)
admin.site.register(Parfum)
