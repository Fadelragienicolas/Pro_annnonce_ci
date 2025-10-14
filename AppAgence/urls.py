from django.urls import path
from . import views

urlpatterns = [
    path("", views.annonce_list, name="annonce_list"),
    path("annonce/<int:pk>/", views.annonce_detail, name="annonce_detail"),
    path("ajouter/", views.annonce_create, name="annonce_create"),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('modifier/<int:pk>/', views.modifier_annonce, name='modifier_annonce'),
    path('supprimer/<int:pk>/', views.supprimer_annonce, name='supprimer_annonce'),
]