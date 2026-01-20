from django.urls import path
from django.shortcuts import redirect
from . import views

def home_view(request):
    if request.user.is_authenticated:
        return redirect('livro_list')
    else:
        return redirect('login')

urlpatterns = [
    path('', home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('livros/', views.livro_list, name='livro_list'),
    path('livros/create/', views.livro_create, name='livro_create'),
    path('livros/<int:pk>/update/', views.livro_update, name='livro_update'),
    path('livros/<int:pk>/delete/', views.livro_delete, name='livro_delete'),
]