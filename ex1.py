nome = input("Digite seu nome: ")
cpf = input("Digite seu CPF: ")
idade = int(input("Digite sua idade: "))
plano = input("Informe o seu plano (bronze, prata ou ouro): ").upper()

print("Nome:", nome)
print("CPF:", cpf)

if plano == "BRONZE":

    print("Filmes disponíveis:")
    print("Forrest Gump")
    print("Toy Story")
    print("O Rei Leão")
    print("Jurassic Park")
    print("Titanic")
    print("Harry Potter e a Pedra Filosofal")
    print("De Volta para o Futuro")

elif plano == "PRATA":

    print("Filmes disponíveis:")
    print("Forrest Gump")
    print("Toy Story")
    print("O Rei Leão")
    print("Jurassic Park")
    print("Titanic")
    print("Harry Potter e a Pedra Filosofal")
    print("De Volta para o Futuro")
    print("Matrix")
    print("Gladiador")
    print("Os Vingadores")

    if idade >= 18:
        print("O Exorcista")
        print("It - A Coisa")
    else:
        print("Você é menor de idade não pode acessar os filmes de terror.")

elif plano == "OURO":

    print("Filmes disponíveis:")
    print("Forrest Gump")
    print("Toy Story")
    print("O Rei Leão")
    print("Jurassic Park")
    print("Titanic")
    print("Harry Potter e a Pedra Filosofal")
    print("De Volta para o Futuro")
    print("Matrix")
    print("Gladiador")
    print("Os Vingadores")
    print("Interestelar")
    print("Clube da Luta")
    print("A Origem")

    if idade >= 18:
        print("O Exorcista")
        print("It - A Coisa")
    else:
        print("Você é menor de idade não pode acessar os filmes de terror.")

else:
    print("Plano inválido.")