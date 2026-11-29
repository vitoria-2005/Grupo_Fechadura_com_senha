"""
Significado dos estados:
  q0   = nenhum digito da senha casou (ou o casamento foi perdido)
  q1   = ultimo digito lido casa com "1"
  q2   = os ultimos digitos casam com "12"
  q3   = os ultimos digitos casam com "121"
  q4   = os ultimos digitos casam com "1213" (fechadura ABRE)
  poco = estado de erro: apareceu simbolo fora do alfabeto 
"""
import sys

ESTADOS = {"q0", "q1", "q2", "q3", "q4", "poco"}
ALFABETO = set("0123456789")
ESTADO_INICIAL = "q0"
ESTADOS_FINAIS = {"q4"}

# Funcao de transicao delta(estado, simbolo) -> estado
# Por padrao qualquer digito volta a q0; sobrescrevemos so o que e diferente.
DELTA = {e: {d: "q0" for d in ALFABETO} for e in ("q0", "q1", "q2", "q3", "q4")}
DELTA["q0"]["1"] = "q1"
DELTA["q1"]["1"] = "q1"; DELTA["q1"]["2"] = "q2"
DELTA["q2"]["1"] = "q3"
DELTA["q3"]["3"] = "q4"; DELTA["q3"]["1"] = "q1"; DELTA["q3"]["2"] = "q2"
DELTA["q4"]["1"] = "q1"
DELTA["poco"] = {d: "poco" for d in ALFABETO}


def passo(estado, simbolo):
    #Aplica uma transicao. Simbolo invalido ou transicao inexistente -> poco.
    if simbolo not in ALFABETO:
        return "poco"
    return DELTA.get(estado, {}).get(simbolo, "poco")


def executar(palavra):
    #Le a palavra simbolo por simbolo. Retorna (aceita, caminho).
    estado = ESTADO_INICIAL
    caminho = [estado]
    for simbolo in palavra:
        estado = passo(estado, simbolo)
        caminho.append(estado)
    return estado in ESTADOS_FINAIS, caminho


def mostrar(palavra):
    aceita, caminho = executar(palavra)
    print(f'Palavra: "{palavra}"')
    print("  Estado depois de cada digito:")
    for i, s in enumerate(palavra):
        print(f"    {s!r} -> {caminho[i + 1]}")
    print("  Caminho:", " -> ".join(caminho))
    print("  Resultado:", "ACEITA" if aceita else "REJEITA")

# É usado quando precisar digitar a palavra 
def main():
    if len(sys.argv) > 1:
        for p in sys.argv[1:]:
            mostrar(p)
        return
    print("Fechadura com senha (AFD). Digite sequencias de digitos; linha vazia = palavra vazia; 'sair' encerra.")
    while True:
        try:
            p = input("> ").strip()
        except EOFError:
            break
        if p.lower() == "sair":
            break
        mostrar(p)


if __name__ == "__main__":
    main()
