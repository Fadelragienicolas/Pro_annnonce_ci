from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages

# Create your views here.
def inscription(request):
    if request.method == 'POST':
        username = request.POST.get("nom_utilisateur")
        email = request.POST.get("email")
        pwd = request.POST.get("pwd")
        cpwd = request.POST.get("cpwd")
        check = request.POST.get("check")
        
        ##verification des champs
        if not username or not email or not pwd or not cpwd:
            messages.error(request, "Tous les champs sont obligatoires.")
            return render(request, 'inscription.html')
        
        ##verifier si les mots de passe correspondent
        if pwd != cpwd:
            messages.error(request, "Les mot de passe ne correspondent pas.")
            return render(request, 'inscription.html')
        
        ##verifier si le nom utilisateur existe deja
        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom utilisateur existe deja.")
            return render(request, 'inscription.html')
        
        ##verifier si l'email est deja utiliser
        if User.objects.filter(email=email).exists():
            messages.error(request, "Ce email est deja utiliser.")
            return render(request, 'inscription.html')
        
        ##creer l'utilisateur
        user = User.objects.create_user(username=username, email=email, password=pwd)
        user.save()
        messages.success(request, "Compte créé avec success ! Vous pouvez vous connecter.")
    return render(request, 'inscription.html')	


def connexion(request):
    if request.method == 'POST':
        username = request.POST.get('nom_utilisateur')
        pwd = request.POST.get('pwd')
        
        user = authenticate(request, username=username, password=pwd)
        if user is not None:
            login(request, user)
            return redirect('annonce_list')
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe est incorrect")
    return render(request, 'connexion.html')