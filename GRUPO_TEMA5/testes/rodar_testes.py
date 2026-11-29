import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from afd import executar

OBRIGATORIAS = [
    ("1213", True), 
    ("121213", True), 
    ("11213", True), 
    ("12123", False),
    ("12131213", True), 
    ("1214", False), 
    ("112121213", True), 
    ("121", False),
]
PROPRIAS = [
    ("01213", True), 
    ("91213", True), 
    ("0001213", True), 
    ("1121213", True),
    ("12121213", True), 
    ("5551213", True), 
    ("121312131213", True),
    ("3121213", True), 
    ("9876541213", True), 
    ("1111213", True),
    ("", False), #para falhar
    ("1", False), 
    ("12", False), 
    ("1212", False),
    ("12130", False), 
    ("2213", False), 
    ("1a213", False),
    ("1213a", False), 
    ("1313", False), 
    ("12134", False),
]

def main():
    falhas = 0
    for titulo, lista in (("OBRIGATORIAS", OBRIGATORIAS), ("PROPRIAS", PROPRIAS)):
        print(f"== {titulo} ==")
        for palavra, esperado in lista:
            obtido, caminho = executar(palavra)
            ok = obtido == esperado
            falhas += not ok
            print(f'{"OK   " if ok else "FALHA"} "{palavra}" esperado={"aceita" if esperado else "rejeita"} '
                  f'obtido={"aceita" if obtido else "rejeita"}  {" -> ".join(caminho)}')
    print(f"\n{'TODOS OS TESTES PASSARAM' if not falhas else str(falhas) + ' FALHA(S)'}")
    sys.exit(1 if falhas else 0)

if __name__ == "__main__":
    main()
