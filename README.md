[README.md](https://github.com/user-attachments/files/35563171/README.md)

GRUPO: Andressa Amaro de Oliveira e Vitória Gonçalves da Silva.

# Grupo — Tema 5: Fechadura com Senha (`1213`)

Implementação em Python de um **Autômato Finito Determinístico (AFD)** que simula o controle de acesso de uma fechadura digital cuja senha de abertura é `1213`. O reconhecimento é realizado símbolo por símbolo, sem uso de expressões regulares ou funções prontas de manipulação de strings.

## 1. Estrutura do Projeto

```
GRUPO_TEMA5/
├── README.md
├── src/
│   └── afd.py            # Definição formal e execução do AFD
├── testes/
│   └── rodar_testes.py   # Teste automatizada (8 obrigatórias + 20 próprias)
└── docs/
    │
    └── diagrama.png      # Diagrama de estados do AFD


```

## 2. Como Executar

### Pré-requisitos

* **Python 3.8+** instalado no sistema (`python` ou `python3`). Nenhuma biblioteca externa é necessária.

### Passo a passo (a partir da raiz `GRUPO_TEMA5/`)

1. **Rodar toda a suíte de testes (28 palavras):**

   ```
   python testes/rodar_testes.py
   
   
   ```

   *(No Linux/macOS, utilize `python3 testes/rodar_testes.py` caso `python` não esteja mapeado).*

2. **Rodar o autômato em modo interativo (digitando palavras):**

   ```
   python src/afd.py
   
   
   ```

   Digite a sequência de dígitos desejada e pressione `Enter`. Pressione apenas `Enter` para testar a palavra vazia ($\varepsilon$) ou digite `sair` para encerrar.

3. **Testar palavras diretamente via linha de comando:**

   ```
   python src/afd.py 1213 121213 1214
   
   
   ```

## 3. Resumo do Relatório Técnico

### 3.1. O Problema e a Linguagem

* **Tema:** Fechadura digital com senha `1213`. A fechadura abre sempre que os **últimos 4 dígitos** digitados forem exatamente `1213`, independentemente do histórico anterior e considerando sobreposições de prefixos (ex.: em `121213`, os dois últimos dígitos de `1212` reaproveitam o início da senha).

* **Alfabeto (**$\Sigma$**):** $\Sigma = \{0, 1, 2, 3, 4, 5, 6, 7, 8, 9\}$.

* **Regra da linguagem (**$L$**):** Conjunto de todas as palavras formadas por dígitos do alfabeto $\Sigma$ (com zero ou mais dígitos iniciais) que terminam exatamente com a sequência `1213`. 

  $$
  L = \{ w \in \Sigma^* \mid w = x \cdot 1213 \text{ para algum } x \in \Sigma^* \}
  $$

### 3.2. Modelagem e Significado dos Estados

Cada estado armazena o **maior prefixo da senha `1213` que coincide com o sufixo da entrada lida até o momento**:

* **`q0` (inicial):** Nenhum dígito útil da senha casou no final da sequência atual (ou o casamento foi perdido).

* **`q1`:** O último dígito lido casa com o prefixo `"1"`.

* **`q2`:** Os dois últimos dígitos lidos casam com o prefixo `"12"`.

* **`q3`:** Os três últimos dígitos lidos casam com o prefixo `"121"`.

* **`q4` (final / aceitação):** Os quatro últimos dígitos lidos casam com `"1213"` (a fechadura **abre**). Caso novos dígitos sejam inseridos após `q4`, o autômato continua transitando a partir do novo sufixo formado (ex.: ler `1` vai para `q1`; ler outro dígito vai para `q0`).

* **`poco` (estado de erro):** Estado absorvente atingido caso seja lido qualquer símbolo fora do alfabeto $\Sigma$ (como letras ou espaços). Uma vez em `poco`, nenhuma entrada futura permite aceitação.

### 3.3. Definição Formal

O AFD é definido formalmente pela 5-tupla $M = (Q, \Sigma, \delta, q_0, F)$:

* $Q = \{q_0, q_1, q_2, q_3, q_4, \text{poco}\}$

* $\Sigma = \{0, 1, 2, 3, 4, 5, 6, 7, 8, 9\}$

* $q_0 = \text{q0}$

* $F = \{\text{q4}\}$

* $\delta: Q \times \Sigma \to Q$, dada pela tabela de transição completa abaixo:

| Estado atual | `1` | `2` | `3` | `0, 4, 5, 6, 7, 8, 9` | Fora de $\Sigma$ | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| **`q0`** | `q1` | `q0` | `q0` | `q0` | `poco` | 
| **`q1`** | `q1` | `q2` | `q0` | `q0` | `poco` | 
| **`q2`** | `q3` | `q0` | `q0` | `q0` | `poco` | 
| **`q3`** | `q1` | `q2` | `q4` | `q0` | `poco` | 
| **`q4` (final)** | `q1` | `q0` | `q0` | `q0` | `poco` | 
| **`poco`** | `poco` | `poco` | `poco` | `poco` | `poco` | 

### 3.4. Diagrama do Autômato

O diagrama completo de transição de estados encontra-se em `docs/diagrama.png`, seguindo exatamente a 5-tupla e a tabela $\delta$ acima.

### 3.5. Resultados dos Testes

Todos os **28 casos de teste** (8 obrigatórios do tema + 20 elaborados pelo grupo, divididos em 10 aceitos e 10 rejeitados) foram executados por `testes/rodar_testes.py` e passaram com **100% de acerto**:

#### Palavras Obrigatórias (8)

| Palavra | Esperado | Obtido | Caminho de Estados | Status | 
| ----- | ----- | ----- | ----- | ----- | 
| `1213` | aceita | aceita | `q0 -> q1 -> q2 -> q3 -> q4` | OK | 
| `121213` | aceita | aceita | `q0 -> q1 -> q2 -> q3 -> q2 -> q3 -> q4` | OK | 
| `11213` | aceita | aceita | `q0 -> q1 -> q1 -> q2 -> q3 -> q4` | OK | 
| `12123` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3 -> q2 -> q0` | OK | 
| `12131213` | aceita | aceita | `q0 -> q1 -> q2 -> q3 -> q4 -> q1 -> q2 -> q3 -> q4` | OK | 
| `1214` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3 -> q0` | OK | 
| `112121213` | aceita | aceita | `q0 -> q1 -> q1 -> q2 -> q3 -> q2 -> q3 -> q2 -> q3 -> q4` | OK | 
| `121` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3` | OK | 

#### Palavras Próprias do Grupo (20)

| Palavra | Esperado | Obtido | Caminho de Estados | Status | 
| ----- | ----- | ----- | ----- | ----- | 
| `01213` | aceita | aceita | `q0 -> q0 -> q1 -> q2 -> q3 -> q4` | OK | 
| `91213` | aceita | aceita | `q0 -> q0 -> q1 -> q2 -> q3 -> q4` | OK | 
| `0001213` | aceita | aceita | `q0 -> q0 -> q0 -> q0 -> q1 -> q2 -> q3 -> q4` | OK | 
| `1121213` | aceita | aceita | `q0 -> q1 -> q1 -> q2 -> q3 -> q2 -> q3 -> q4` | OK | 
| `12121213` | aceita | aceita | `q0 -> q1 -> q2 -> q3 -> q2 -> q3 -> q2 -> q3 -> q4` | OK | 
| `5551213` | aceita | aceita | `q0 -> q0 -> q0 -> q0 -> q1 -> q2 -> q3 -> q4` | OK | 
| `121312131213` | aceita | aceita | `q0 -> q1 -> q2 -> q3 -> q4 -> q1 -> q2 -> q3 -> q4 -> q1 -> q2 -> q3 -> q4` | OK | 
| `3121213` | aceita | aceita | `q0 -> q0 -> q1 -> q2 -> q3 -> q2 -> q3 -> q4` | OK | 
| `9876541213` | aceita | aceita | `q0 -> q0 -> q0 -> q0 -> q0 -> q0 -> q0 -> q1 -> q2 -> q3 -> q4` | OK | 
| `1111213` | aceita | aceita | `q0 -> q1 -> q1 -> q1 -> q1 -> q2 -> q3 -> q4` | OK | 
| `""` (vazia) | rejeita | rejeita | `q0` | OK | 
| `1` | rejeita | rejeita | `q0 -> q1` | OK | 
| `12` | rejeita | rejeita | `q0 -> q1 -> q2` | OK | 
| `1212` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3 -> q2` | OK | 
| `12130` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3 -> q4 -> q0` | OK | 
| `2213` | rejeita | rejeita | `q0 -> q0 -> q0 -> q1 -> q0` | OK | 
| `1a213` | rejeita | rejeita | `q0 -> q1 -> poco -> poco -> poco -> poco` | OK | 
| `1213a` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3 -> q4 -> poco` | OK | 
| `1313` | rejeita | rejeita | `q0 -> q1 -> q0 -> q1 -> q0` | OK | 
| `12134` | rejeita | rejeita | `q0 -> q1 -> q2 -> q3 -> q4 -> q0` | OK | 

### 3.6. Decisões de Projeto e Limitações

* **Reaproveitamento de prefixos sem retrocesso:** Em vez de voltar sempre para `q0` diante de um dígito que foge da sequência, decidimos modelar as transições de retorno (`q3 --2--> q2` e `q3 --1--> q1`) para reaproveitar partes da senha já digitadas. Isso garante que entradas com sobreposição, como `121213`, sejam reconhecidas corretamente em uma única leitura da esquerda para a direita.

* **Estado poço explícito (`poco`):** Decidimos criar um estado absorvente dedicado para qualquer símbolo fora de `0-9`, mantendo o autômato determinístico e total mesmo diante de entradas inválidas.

### 3.7. Expressão Regular Equivalente

Na notação clássica da disciplina, a linguagem reconhecida pelo AFD é descrita pela expressão regular:

$$
(0 + 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9)^* \, 1 \, 2 \, 1 \, 3
$$

**Relação com o autômato:** A expressão regular mostra de forma direta a estrutura das palavras aceitas: qualquer sequência de zero ou mais dígitos do alfabeto no início, representada por $(0 + 1 + \dots + 9)^*$, seguida obrigatoriamente pelos quatro dígitos finais `1213`. No AFD, os estados `q0` a `q4` fazem exatamente esse papel sem precisar "adivinhar" onde termina o prefixo aleatório e onde começa a senha: enquanto lê os dígitos iniciais, o autômato vai acompanhando o quanto do final da entrada já se parece com `1213` e só termina no estado de aceitação `q4` se os quatro últimos símbolos lidos fecharem a senha completa.
