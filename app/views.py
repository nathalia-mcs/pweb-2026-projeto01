from django.shortcuts import render

def index(request):
    return render(request, 'app/index.html')

def visao(request):
    lista_historico = [
        {"Produtora": "Skydance Animation"},
        {"Lançamento": "1 de maio de 2026(mundial)"},
        {"Gêneros": "Animação, Infantil, Aventura, Comédia"},
        {"Diretor": "Nathan Greno"},
    ]
    context = {
        "historico": lista_historico,
    }
    return render(request, 'app/visao.html', context)

def elenco(request):
    lista_elenco = [
        {"nome": "Juno Temple", "idade": 36, "profissao": "Atriz inglesa", "personagem": "Ivy", "imagem": "../static/app/assets/img/team/junoElenco.webp"},
        {"nome": "Tracy Morgan", "idade": 57, "profissao": "Ator e comediante", "personagem": "Boogle", "imagem": "../static/app/assets/img/team/tracy.jpg"},
        {"nome": "Michael B. Jordan", "idade": 39, "profissao": "Ator norte-americano", "personagem": "Ollie", "imagem": "../static/app/assets/img/team/michael.webp"},
        {"nome": "Ambika Mod", "idade": 30, "profissao": "Atriz e comediante", "personagem": "Violet", "imagem": "../static/app/assets/img/team/ambika.jpg"},
        {"nome": "Cedric the Entertainer", "idade": 62, "profissao": "Ator e comediante", "Personagem": "Caloo", "imagem": "../static/app/assets/img/team/cedric.webp"},
        {"nome": "Justina Machado", "idade": 53, "profissao": "Atriz americana", "personagem": "Calli", "imagem": "../static/app/assets/img/team/justina.jpg"},
    ]

    context = {
        "elenco": lista_elenco,
    }
    return render(request, 'app/elenco.html', context)

def sobre(request):
    lista_sobre = [
        {"objetivo":"Apresentar informações, curiosidades e detalhes sobre o filme Como Mágica, proporcionando uma experiência interativa e informativa para os fãs da obra."},
        {"Desenvolvedora": "Nathalia Cordeiro, Acadêmica em InfoWeb"},
        {"Tecnologias":"HTML5, CSS3, JS, BOODSTRAP, DJANGO"},
    ]
    context = {
        "sobre": lista_sobre,
    }
    return render(request, 'app/sobre.html', context)