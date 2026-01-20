from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Livro
from .forms import LivroForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('livro_list')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('livro_list')
        else:
            messages.error(request, 'Credenciais inválidas.')
    return render(request, 'livros/login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('livro_list')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'livros/register.html', {'form': form})

@login_required
def livro_list(request):
    livros = Livro.objects.filter(usuario=request.user)
    return render(request, 'livros/livro_list.html', {'livros': livros})

@login_required
def livro_create(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            livro = form.save(commit=False)
            livro.usuario = request.user
            livro.save()
            return redirect('livro_list')
    else:
        form = LivroForm()
    return render(request, 'livros/livro_form.html', {'form': form})

@login_required
def livro_update(request, pk):
    livro = get_object_or_404(Livro, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect('livro_list')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'livros/livro_form.html', {'form': form})

@login_required
def livro_delete(request, pk):
    livro = get_object_or_404(Livro, pk=pk, usuario=request.user)
    if request.method == 'POST':
        livro.delete()
        return redirect('livro_list')
    return render(request, 'livros/livro_confirm_delete.html', {'livro': livro})

def logout_view(request):
    logout(request)
    return redirect('login')
