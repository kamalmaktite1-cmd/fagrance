from django.db import models
from django.contrib.auth.models import User

class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    def __str__(self): return self.nom

class Parfum(models.Model):
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name='parfums')
    nom = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='parfums/')
    stock = models.IntegerField(default=10)
    origine = models.CharField(max_length=100, default="Grasse, France")
    def __str__(self): return self.nom

class Commande(models.Model):
    STATUS = (('En cours', 'En cours'), ('Expédiée', 'Expédiée'), ('Livrée', 'Livrée'))
    MODES = (('PayPal', 'PayPal'), ('Wafacash', 'Wafacash'), ('Cash Plus', 'Cash Plus'), ('Western Union', 'Western Union'))
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    nom_complet = models.CharField(max_length=200)
    email = models.EmailField()
    adresse = models.TextField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    mode_paiement = models.CharField(max_length=50, choices=MODES, default='Wafacash')
    date_creation = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS, default='En cours')
    paye = models.BooleanField(default=False)

    def __str__(self): return f"Commande {self.id} - {self.nom_complet}"
