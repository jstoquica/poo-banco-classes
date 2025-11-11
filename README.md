# Sistema Bancário em Python (Exemplo de Classes)

Este projeto tem como objetivo introduzir o conceito de **classes e objetos em Python**, como um primeiro passo para compreender os princípios da **Programação Orientada a Objetos (POO)**.

O sistema simula um banco simplificado, permitindo **criar contas**, **realizar depósitos**, **saques**, **transferências** e **consultar saldos**, tudo através de um menu interativo no terminal (CRUD).

---

## Estrutura de Arquivos

O projeto é composto por três arquivos principais:

### 1. `conta.py`
Define a classe `Conta`, que representa uma conta bancária individual.

Cada conta possui:
- Atributos: número da conta, nome do titular e saldo.
- Métodos: operações que a conta pode realizar (como `creditar`, `debitar` e exibir saldo).

Funções principais:
- `creditar(valor)`: adiciona um valor ao saldo.  
- `debitar(valor)`: retira um valor do saldo, se houver saldo suficiente.  
- `get_saldo()`, `get_numero()`, `get_titular()`: métodos de acesso.  
- `__str__()`: exibe informações da conta de forma legível.

---

### 2. `banco.py`
Define a classe `Banco`, responsável por gerenciar várias contas.

Essa classe utiliza a `Conta` e demonstra como uma classe pode conter objetos de outra classe, representando a relação **“um banco tem contas”**.

Principais métodos:
- `cadastrar(titular, saldo_inicial)`: cria uma nova conta com um número gerado automaticamente.  
- `procurar_conta(numero)`: busca uma conta pelo número.  
- `creditar(numero, valor)`: realiza depósito em uma conta existente.  
- `debitar(numero, valor)`: realiza saque de uma conta existente.  
- `transferir(origem, destino, valor)`: transfere valores entre duas contas.  
- `remover_conta(numero)`: exclui uma conta cadastrada.  
- `listar_contas()`: mostra todas as contas cadastradas.

---

### 3. `main.py`
É o arquivo principal do programa, responsável pela interação com o usuário.  
Ele apresenta um menu no terminal, onde o usuário pode escolher a operação desejada.

Exemplo de opções:
1. Cadastrar nova conta  
2. Consultar saldo  
3. Depositar  
4. Sacar  
5. Transferir  
6. Listar contas  
7. Remover conta  
0. Sair  

O `main.py` utiliza a classe `Banco` para executar as operações e exibir mensagens ao usuário.

---

## Como Executar

1. Certifique-se de ter o **Python 3** instalado no computador.  
   Verifique com:
   ```bash
   python --version
2. Coloque os três arquivos (`conta.py`, `banco.py`, `main.py`) na mesma pasta.
3. No terminal, entre na pasta do projeto e execute:
   ```bash
   python3 main.py
