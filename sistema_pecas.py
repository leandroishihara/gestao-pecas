"""
=====================================================================
 Desafio de Automação Digital: Gestão de Peças, Qualidade e Armazenamento
 Disciplina: Algoritmos e Lógica de Programação
=====================================================================

Sistema de controle de produção e qualidade de peças industriais.

Critérios de aprovação:
    - Peso entre 95g e 105g (inclusive)
    - Cor azul ou verde
    - Comprimento entre 10cm e 20cm (inclusive)

Regras de armazenamento:
    - Peças aprovadas são guardadas em caixas
    - Cada caixa comporta no máximo 10 peças
    - Ao atingir a capacidade, a caixa é fechada e uma nova é iniciada
"""

# ---------------------------------------------------------------------
# CONSTANTES DE NEGÓCIO
# ---------------------------------------------------------------------
PESO_MIN = 95.0
PESO_MAX = 105.0
COMPRIMENTO_MIN = 10.0
COMPRIMENTO_MAX = 20.0
CORES_PERMITIDAS = ("azul", "verde")
CAPACIDADE_CAIXA = 10

# ---------------------------------------------------------------------
# ESTRUTURAS DE DADOS GLOBAIS
# ---------------------------------------------------------------------
pecas_aprovadas = []   # peças aprovadas ainda não armazenadas em caixa fechada
pecas_reprovadas = []  # peças reprovadas com seus motivos
caixas_fechadas = []   # lista de caixas que já atingiram capacidade máxima
caixa_atual = []       # caixa em uso (recebe novas peças aprovadas)


# ---------------------------------------------------------------------
# FUNÇÕES AUXILIARES DE ENTRADA
# ---------------------------------------------------------------------
def ler_float(mensagem):
    """Lê um número decimal do usuário, validando o formato."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print("  ⚠ Valor inválido. Digite um número (ex.: 100 ou 99.5).")


def ler_texto(mensagem):
    """Lê um texto não vazio do usuário."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("  ⚠ O valor não pode ser vazio.")


# ---------------------------------------------------------------------
# REGRAS DE QUALIDADE
# ---------------------------------------------------------------------
def avaliar_peca(peca):
    """
    Avalia uma peça segundo os critérios de qualidade.
    Retorna uma tupla (aprovada: bool, motivos: list[str]).
    Se aprovada, motivos = [].
    Se reprovada, motivos contém todos os critérios não atendidos.
    """
    motivos = []

    if not (PESO_MIN <= peca["peso"] <= PESO_MAX):
        motivos.append(
            f"peso fora do padrão ({peca['peso']}g — esperado entre "
            f"{PESO_MIN}g e {PESO_MAX}g)"
        )

    if peca["cor"].lower() not in CORES_PERMITIDAS:
        motivos.append(
            f"cor inválida ('{peca['cor']}' — esperado azul ou verde)"
        )

    if not (COMPRIMENTO_MIN <= peca["comprimento"] <= COMPRIMENTO_MAX):
        motivos.append(
            f"comprimento fora do padrão ({peca['comprimento']}cm — esperado "
            f"entre {COMPRIMENTO_MIN}cm e {COMPRIMENTO_MAX}cm)"
        )

    aprovada = len(motivos) == 0
    return aprovada, motivos


# ---------------------------------------------------------------------
# ARMAZENAMENTO EM CAIXAS
# ---------------------------------------------------------------------
def armazenar_em_caixa(peca):
    """
    Coloca a peça aprovada na caixa atual.
    Se a caixa atingir a capacidade máxima, fecha-a e inicia uma nova.
    """
    global caixa_atual

    caixa_atual.append(peca)

    if len(caixa_atual) == CAPACIDADE_CAIXA:
        caixas_fechadas.append(caixa_atual)
        print(f"  📦 Caixa #{len(caixas_fechadas)} fechada com "
              f"{CAPACIDADE_CAIXA} peças. Nova caixa iniciada.")
        caixa_atual = []


# ---------------------------------------------------------------------
# OPÇÕES DO MENU
# ---------------------------------------------------------------------
def cadastrar_peca():
    """Opção 1 — solicita os dados da peça e a avalia."""
    print("\n--- Cadastro de Nova Peça ---")
    id_peca = ler_texto("ID da peça: ")

    # Verifica se já existe peça com esse ID
    todos_ids = (
        [p["id"] for p in pecas_aprovadas]
        + [p["id"] for p in pecas_reprovadas]
        + [p["id"] for caixa in caixas_fechadas for p in caixa]
        + [p["id"] for p in caixa_atual]
    )
    if id_peca in todos_ids:
        print(f"  ⚠ Já existe uma peça cadastrada com o ID '{id_peca}'.")
        return

    peso = ler_float("Peso (g): ")
    cor = ler_texto("Cor: ").lower()
    comprimento = ler_float("Comprimento (cm): ")

    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
    }

    aprovada, motivos = avaliar_peca(peca)

    if aprovada:
        pecas_aprovadas.append(peca)
        armazenar_em_caixa(peca)
        print(f"  ✔ Peça '{id_peca}' APROVADA e armazenada.")
    else:
        peca["motivos"] = motivos
        pecas_reprovadas.append(peca)
        print(f"  ✘ Peça '{id_peca}' REPROVADA pelos motivos:")
        for m in motivos:
            print(f"     - {m}")


def listar_pecas():
    """Opção 2 — mostra peças aprovadas e reprovadas."""
    print("\n--- Peças Aprovadas ---")
    if not pecas_aprovadas:
        print("  (nenhuma peça aprovada)")
    else:
        for p in pecas_aprovadas:
            print(f"  • ID {p['id']} | peso {p['peso']}g | "
                  f"cor {p['cor']} | comprimento {p['comprimento']}cm")

    print("\n--- Peças Reprovadas ---")
    if not pecas_reprovadas:
        print("  (nenhuma peça reprovada)")
    else:
        for p in pecas_reprovadas:
            print(f"  • ID {p['id']} | peso {p['peso']}g | "
                  f"cor {p['cor']} | comprimento {p['comprimento']}cm")
            for m in p["motivos"]:
                print(f"      → {m}")


def remover_peca():
    """Opção 3 — remove uma peça pelo ID."""
    global caixa_atual
    print("\n--- Remoção de Peça ---")
    id_peca = ler_texto("Digite o ID da peça a remover: ")

    # Tenta remover das reprovadas
    for p in pecas_reprovadas:
        if p["id"] == id_peca:
            pecas_reprovadas.remove(p)
            print(f"  ✔ Peça '{id_peca}' removida das reprovadas.")
            return

    # Tenta remover das aprovadas (e da caixa atual, se estiver nela)
    for p in pecas_aprovadas:
        if p["id"] == id_peca:
            pecas_aprovadas.remove(p)
            if p in caixa_atual:
                caixa_atual.remove(p)
                print(f"  ✔ Peça '{id_peca}' removida das aprovadas "
                      f"e da caixa em uso.")
            else:
                print(f"  ⚠ Peça '{id_peca}' removida das aprovadas, "
                      f"mas já estava em caixa fechada — a caixa permanece.")
            return

    # Tenta remover de uma caixa fechada
    for i, caixa in enumerate(caixas_fechadas, start=1):
        for p in caixa:
            if p["id"] == id_peca:
                caixa.remove(p)
                if p in pecas_aprovadas:
                    pecas_aprovadas.remove(p)
                print(f"  ✔ Peça '{id_peca}' removida da caixa #{i}.")
                return

    print(f"  ⚠ Peça '{id_peca}' não encontrada no sistema.")


def listar_caixas_fechadas():
    """Opção 4 — exibe todas as caixas que atingiram capacidade máxima."""
    print("\n--- Caixas Fechadas ---")
    if not caixas_fechadas:
        print("  (nenhuma caixa fechada até o momento)")
        return

    for i, caixa in enumerate(caixas_fechadas, start=1):
        print(f"\n  📦 Caixa #{i} — {len(caixa)} peças:")
        for p in caixa:
            print(f"     • ID {p['id']} | peso {p['peso']}g | "
                  f"cor {p['cor']} | comprimento {p['comprimento']}cm")

    if caixa_atual:
        print(f"\n  ⏳ Caixa em uso (ainda aberta): {len(caixa_atual)} de "
              f"{CAPACIDADE_CAIXA} peças.")


def gerar_relatorio():
    """Opção 5 — relatório consolidado da produção."""
    print("\n========================================")
    print("        RELATÓRIO FINAL DE PRODUÇÃO")
    print("========================================")
    total_aprovadas = len(pecas_aprovadas)
    total_reprovadas = len(pecas_reprovadas)
    total_caixas_fechadas = len(caixas_fechadas)
    pecas_em_caixa_aberta = len(caixa_atual)

    print(f"Total de peças aprovadas:        {total_aprovadas}")
    print(f"Total de peças reprovadas:       {total_reprovadas}")
    print(f"Caixas fechadas (10 peças):      {total_caixas_fechadas}")
    print(f"Peças na caixa em uso:           {pecas_em_caixa_aberta}")
    print(f"Total de caixas utilizadas:      "
          f"{total_caixas_fechadas + (1 if pecas_em_caixa_aberta else 0)}")

    if total_reprovadas > 0:
        print("\n--- Motivos de reprovação ---")
        contagem_motivos = {}
        for p in pecas_reprovadas:
            for m in p["motivos"]:
                # Agrupa por tipo (peso, cor ou comprimento)
                if m.startswith("peso"):
                    chave = "Peso fora do padrão"
                elif m.startswith("cor"):
                    chave = "Cor inválida"
                else:
                    chave = "Comprimento fora do padrão"
                contagem_motivos[chave] = contagem_motivos.get(chave, 0) + 1

        for motivo, qtd in contagem_motivos.items():
            print(f"  • {motivo}: {qtd} ocorrência(s)")

        print("\n--- Detalhamento das peças reprovadas ---")
        for p in pecas_reprovadas:
            print(f"  • ID {p['id']}:")
            for m in p["motivos"]:
                print(f"      → {m}")

    print("========================================\n")


# ---------------------------------------------------------------------
# MENU PRINCIPAL
# ---------------------------------------------------------------------
def exibir_menu():
    print("\n========================================")
    print("   SISTEMA DE GESTÃO DE PEÇAS - v1.0")
    print("========================================")
    print(" 1. Cadastrar nova peça")
    print(" 2. Listar peças aprovadas/reprovadas")
    print(" 3. Remover peça cadastrada")
    print(" 4. Listar caixas fechadas")
    print(" 5. Gerar relatório final")
    print(" 0. Sair")
    print("========================================")


def main():
    opcoes = {
        "1": cadastrar_peca,
        "2": listar_pecas,
        "3": remover_peca,
        "4": listar_caixas_fechadas,
        "5": gerar_relatorio,
    }

    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "0":
            print("\nEncerrando o sistema. Até logo! 👋\n")
            break
        elif escolha in opcoes:
            opcoes[escolha]()
        else:
            print("  ⚠ Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
