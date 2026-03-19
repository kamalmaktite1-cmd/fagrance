from django.contrib import admin
from django.urls import path, re_path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from boutique import views

urlpatterns = [
    # Administration Django
    path('admin/', admin.site.urls),

    # Accueil & Filtrage par catégorie
    path('', views.home, name='home'),
    path('category/<slug:category_slug>/', views.home, name='parfums_par_categorie'),
    
    # Gestion du Panier (Ajouter, Retirer, Diminuer)
    path('cart/', views.cart_detail, name='cart_detail'),
    path('ajouter/<int:parfum_id>/', views.add_to_cart, name='add_to_cart'),
    path('retirer/<int:parfum_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('diminuer/<int:parfum_id>/', views.decrement_cart, name='decrement_cart'),
    
    # Tunnel de Commande & Succès
    path('checkout/', views.checkout, name='checkout'),
    path('success/', views.order_success, name='order_success'),
    
    # Comptes Clients & Authentification (Inscription, Login, Logout, Profil)
    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', auth_views.LoginView.as_view(template_name='boutique/connexion.html'), name='login'),
    path('deconnexion/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('mon-compte/', views.mon_compte, name='mon_compte'),

    # --- SERVIR LES IMAGES (MEDIA) MEME EN PRODUCTION (DEBUG=False) ---
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    
    # --- SERVIR LES FICHIERS STATIQUES (CSS/JS) EN DEVELOPPEMENT ---
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Ajout optionnel pour le mode Debug local
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
