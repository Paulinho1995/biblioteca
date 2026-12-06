from django.urls import path
from .views import listar_ou_criar_livros, detalhe_livro

urlpatterns = [
    path('livros/', listar_ou_criar_livros),
    path('livros/<int:id>/', detalhe_livro),
]