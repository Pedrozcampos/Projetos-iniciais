from peewee import IntegrityError, DoesNotExist
from database import db, Usuario, Anuncio

db.connect()

db.create_tables([Usuario, Anuncio])
print("Bem Vindo ao menu!")
while True:
    print("-" * 22)
    print("Selecione uma opção")
    opcao = int(input(
        "[1] Criar um usuario\n" +
        "[2] Criar um anúncio\n" +
        "[3] Ver seus anúncios\n" +
        "[4] Ver anúncios no sistema\n" +
        "[0] Sair\n" +
        "-->"
    ))
# -------------------------
# - CRIAÇÂO DE USUARIO [1]
# -------------------------
    if opcao == 1:
        try:
            nome_criar = input("Digite o nome do usuario: ")
            email_criar = input("Digite o email do usuario: ")
            senha_criar = input("Digite a senha do usuario: ")
            usuario = Usuario.create(nome=nome_criar, email=email_criar, senha=senha_criar)
            print("\nUsuario criado com sucesso!")
            print(F"ID:", usuario.id )
            print(F"Nome:", usuario.nome)
            print(F"Email:", usuario.email)

        except IntegrityError:
            print("\nErro! Email ja cadastrado, tente novamente.")
# -------------------------
# - CRIAÇÂO DE ANÚNCIO [2]
# -------------------------
    elif opcao == 2:
        try:
            print("\nFaça login para criar um anúncio.")
            usuario_entrar = input("Digite o nome do usuario: ")
            email_entrar = input("Digite o email do usuario: ")
            senha_entrar = input("Digite a senha do usuario: ")
            usuario_logado = Usuario.get(
                (Usuario.nome == usuario_entrar) &
                (Usuario.email == email_entrar) &
                (Usuario.senha == senha_entrar)
            )
        except DoesNotExist:
            print("Usuario, email ou senha incorreto! Reinicie e tente novamente.")
            break
        print("Login feito com sucesso!")
        print()

        titulo_criar = input("Digite o titulo do anúncio: ")
        descricao_criar = input("Digite a descrição do anúncio: ")
        try:
            valor_criar = float(input("Digite o valor do anúncio: "))
        except ValueError:
            print("Por gentileza, digite apenas números.")
            break

        anuncio = Anuncio.create(
            usuario=usuario_logado,
            titulo=titulo_criar,
            descricao=descricao_criar,
            valor=valor_criar
        )
        print("Anúncio criado com sucesso!")
# -------------------------
# - VER SEU ANÚNCIOS [3]
# -------------------------
    elif opcao == 3:
        try:
            print("\nFaça login para criar um anúncio.")
            usuarioA = input("Digite o nome do usuario: ")
            emailA = input("Digite o email do usuario: ")
            senhaA = input("Digite a senha do usuario: ")
            usuario_logado = Usuario.get(
                (Usuario.nome == usuarioA) &
                (Usuario.email == emailA) &
                (Usuario.senha == senhaA)
            )
        except DoesNotExist:
            print("Usuario, email ou senha incorreto! Reinicie e tente novamente.")
            break
        anuncios_usuario = Anuncio.select().join(Usuario).where(Usuario.email == emailA)
        for a in anuncios_usuario:
            print("->", a.id, a.titulo, a.valor)
            print(
                "-" * 30,
                "Anúncios acima, pesquisa finalizada."
            )
            break
# -------------------------
# - VER ANÚNCIOS [4]
# -------------------------
    elif opcao == 4:
        print("=" * 25)
        print("Lista de todos anúncios em nosso sistema:")
        print("=" * 25)

        anuncios = Anuncio.select()

        if not anuncios.exists():
            print("Nenhum anúncio foi encontrado.")
        for anuncio in anuncios:
            print(f"\nID do Anúncio: {anuncio.id}")
            print(f"Título: {anuncio.titulo}")
            print(f"Descrição: {anuncio.descricao}")
            print(f"Valor: R$ {anuncio.valor:.2f}")
            # anunciante
            print(F"Anunciado por: {anuncio.usuario.nome} (ID: {anuncio.usuario.id})")
            print("-" * 30)

    elif opcao == 0:
        print("Obrigado por usar o programa!")
        db.close()
        break