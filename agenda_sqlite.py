import sqlite3

# === Conexão com o banco de dados ===
conn = sqlite3.connect("agenda.db")
cursor = conn.cursor()

# === Criação da tabela (caso não exista) ===
cursor.execute("""
CREATE TABLE IF NOT EXISTS contatos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    email TEXT
)
""")
conn.commit()

# === Funções CRUD ===

def criar_contato():
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()

    cursor.execute("INSERT INTO contatos (nome, telefone, email) VALUES (?, ?, ?)", (nome, telefone, email))
    conn.commit()
    print(f"\n✅ Contato '{nome}' adicionado com sucesso!\n")


def listar_contatos():
    cursor.execute("SELECT * FROM contatos")
    contatos = cursor.fetchall()

    if contatos:
        print("\n=== Lista de Contatos ===")
        for contato in contatos:
            print(f"ID: {contato[0]} | Nome: {contato[1]} | Telefone: {contato[2]} | E-mail: {contato[3]}")
    else:
        print("\n⚠️ Nenhum contato encontrado.\n")


def atualizar_contato():
    listar_contatos()
    contato_id = input("\nDigite o ID do contato a ser atualizado: ")

    cursor.execute("SELECT * FROM contatos WHERE id = ?", (contato_id,))
    contato = cursor.fetchone()

    if contato:
        novo_nome = input(f"Novo nome ({contato[1]}): ") or contato[1]
        novo_telefone = input(f"Novo telefone ({contato[2]}): ") or contato[2]
        novo_email = input(f"Novo e-mail ({contato[3]}): ") or contato[3]

        cursor.execute("""
        UPDATE contatos SET nome = ?, telefone = ?, email = ? WHERE id = ?
        """, (novo_nome, novo_telefone, novo_email, contato_id))
        conn.commit()
        print("\n✅ Contato atualizado com sucesso!\n")
    else:
        print("\n❌ Contato não encontrado!\n")


def deletar_contato():
    listar_contatos()
    contato_id = input("\nDigite o ID do contato a ser deletado: ")

    cursor.execute("SELECT * FROM contatos WHERE id = ?", (contato_id,))
    contato = cursor.fetchone()

    if contato:
        confirmar = input(f"Tem certeza que deseja excluir '{contato[1]}'? (s/n): ").lower()
        if confirmar == "s":
            cursor.execute("DELETE FROM contatos WHERE id = ?", (contato_id,))
            conn.commit()
            print("\n🗑️ Contato deletado com sucesso!\n")
        else:
            print("\n❎ Ação cancelada.\n")
    else:
        print("\n❌ Contato não encontrado!\n")


# === Menu principal ===
def menu():
    while True:
        print("""
==============================
     📒 AGENDA DE CONTATOS
==============================
1. Adicionar contato
2. Listar contatos
3. Atualizar contato
4. Deletar contato
0. Sair
==============================
""")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar_contato()
        elif opcao == "2":
            listar_contatos()
        elif opcao == "3":
            atualizar_contato()
        elif opcao == "4":
            deletar_contato()
        elif opcao == "0":
            print("\n👋 Encerrando programa...")
            break
        else:
            print("\n⚠️ Opção inválida! Tente novamente.\n")


if __name__ == "__main__":
    menu()
    conn.close()


                    