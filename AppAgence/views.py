from django.shortcuts import render, redirect, get_object_or_404
from .models import Annonce, Categorie
from .form import AnnonceForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

# Liste des annonces
def annonce_list(request):
    categorie_id = request.GET.get("categorie")
    ville = request.GET.get("ville")
    annonces = Annonce.objects.filter(valide_annonce = True).order_by("-date_pub")

    if categorie_id:
        annonces = annonces.filter(categorie_id=categorie_id)
    if ville:
        annonces = annonces.filter(ville__icontains=ville)

    categories = Categorie.objects.all()
    return render(request, "liste.html", {"annonces": annonces, "categories": categories})

# Détail
def annonce_detail(request, pk):
    annonce = get_object_or_404(Annonce, pk=pk)
    return render(request, "detail.html", {"annonce": annonce})

@login_required(login_url='connexion')
# Publier
def annonce_create(request):    
    if request.method == "POST":
        form = AnnonceForm(request.POST, request.FILES)
        if form.is_valid():
            annonce = form.save(commit=False)
            annonce.auteur = request.user
            annonce.save()
            messages.success(request, "Annonce publier avec success")
            return redirect("annonce_create")
    else:
        form = AnnonceForm()
    return render(request, "create.html", {"form": form})


@login_required(login_url='connexion')
def dashboard(request):
    annonces = Annonce.objects.filter(auteur=request.user).order_by('-date_pub')
    return render(request, 'tableau_de_bord.html', {'annonces': annonces})



@login_required(login_url='connexion')
def modifier_annonce(request, pk):
    annonce = get_object_or_404(Annonce, pk=pk, auteur=request.user)
    if request.method == 'POST':
        form = AnnonceForm(request.POST, instance=annonce)
        if form.is_valid():
            form.save()
            return redirect('tableau_de_bord')
    else:
        form = AnnonceForm(instance=annonce)
    return render(request, 'modifier_annonce.html', {'form': form})


@login_required(login_url='connexion')
def supprimer_annonce(request, pk):
    annonce = get_object_or_404(Annonce, pk=pk, auteur=request.user)
    if request.method == 'POST':
        annonce.delete()
        return redirect('supprimer_annonce')
    return render(request, 'supprimer_annonce.html', {'annonce': annonce})
    