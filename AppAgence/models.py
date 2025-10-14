from django.db import models
from django.contrib.auth.models import User


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.nom

class Annonce(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.DecimalField(max_digits=12, decimal_places=2)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name="annonces")
    ville = models.CharField(max_length=100)
    image = models.ImageField(upload_to="annonces/", blank=True, null=True)
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    date_pub = models.DateTimeField(auto_now_add=True)
    valide_annonce = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.titre} - {self.categorie.nom}"
    

