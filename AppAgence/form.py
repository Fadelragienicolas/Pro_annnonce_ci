from django import forms
from .models import Annonce

class AnnonceForm(forms.ModelForm):
    class Meta:
        model = Annonce
        fields = ["titre", "description", "prix", "categorie", "ville", "image"]
        
        widgets = {
            "titre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholser": "Titre de annonce"
            }),
            
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholser": "Décrivez votre annonce...",
                "rows": 4
            }),
            
            "prix": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholser": "Prix en F CFA"
            }),
                        
            "categorie": forms.Select(attrs={
                "class": "form-select",
            }),
            
            "ville": forms.TextInput(attrs={
                "class": "form-control",
                "placeholser": "Ville"
            }),
            
            "image": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }
        