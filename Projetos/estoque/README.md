# Simulador de Estoque e Compras

## Sobre o projeto

Este programa simula um sistema simples de estoque e compras, permitindo que o usuário informe a quantidade desejada de cada produto disponível.

O sistema verifica se existe estoque suficiente para atender ao pedido, valida as quantidades informadas, calcula os valores das compras e atualiza automaticamente o estoque após cada compra válida.

O objetivo do exercício é praticar estruturas de repetição, condicionais, tratamento de erros e manipulação de dicionários em Python.

## Funcionalidades

- Identificação de produtos com estoque zerado.
- Solicitação da quantidade desejada de cada produto.
- Validação da quantidade solicitada.
- Impedimento de compras superiores à quantidade disponível.
- Tratamento de entradas não numéricas com `try/except`.
- Cálculo do valor de cada compra.
- Atualização automática do estoque após uma compra válida.
- Contabilização de produtos com compras válidas.
- Apresentação do valor total das compras realizadas.
- Exibição do estoque atualizado ao finalizar a execução.

## Conceitos de Python aplicados

Durante o desenvolvimento, foram utilizados:

- **Dicionários aninhados:** armazenamento dos produtos, preços e quantidades em estoque.
- **Laço `for`:** percorre os produtos cadastrados.
- **Laço `while`:** mantém a solicitação de quantidade ativa até receber uma entrada válida.
- **Condicionais `if/else`:** verificam as condições do estoque e validam as quantidades.
- **`try/except`:** trata erros causados por entradas que não podem ser convertidas para números inteiros.
- **`continue`:** interrompe a iteração atual e retorna ao início do laço.
- **`break`:** encerra o laço `while` após uma compra válida.
- **Acumuladores:** utilização de `soma` para calcular o valor total das compras.
- **Contadores:** utilização de `contador` para registrar as compras válidas.
- **Atualização de dicionários:** alteração direta da quantidade disponível no estoque.

## Lógica de funcionamento

1. O programa percorre todos os produtos cadastrados.
2. Verifica se algum produto está com o estoque zerado. Caso esteja, informa o usuário e passa para o próximo produto.
3. Solicita a quantidade desejada.
4. Verifica se a quantidade solicitada está disponível no estoque.
5. Valida se a quantidade informada está dentro do intervalo permitido (1 a 100).
6. Caso a entrada seja válida, calcula o valor da compra e atualiza o estoque.
7. Acumula o valor da compra e incrementa o contador de compras válidas.
8. Ao finalizar, apresenta o resumo das compras e o estoque atualizado.

## Decisões que tomei

### 1. Verificação do estoque zerado antes do `while`

Decidi colocar a verificação do estoque zerado antes do `while` porque não faz sentido solicitar uma quantidade de um produto que não está disponível.

Se essa verificação estivesse dentro do `while`, o programa exibiria repetidamente a mensagem de estoque zerado, pois o `continue` faria o laço retornar ao início, criando um loop infinito.

Colocando essa condição antes do laço, o programa identifica o problema e utiliza `continue` para passar diretamente ao próximo produto do `for`.

### 2. Diferença entre tratamento de exceções e validações

Utilizei `try/except` para tratar entradas que não podem ser convertidas em números inteiros, como quando o usuário digita letras no lugar de uma quantidade.

Já para impedir compras superiores ao estoque, utilizei uma condição `if`, pois o valor informado pode ser um número válido para o Python, mas não atende às regras do sistema.

Dessa forma, o `try/except` trata erros de execução relacionados à conversão, enquanto o `if` verifica se os dados atendem às condições estabelecidas pelo programa.

### 3. Atualização da quantidade em estoque

Utilizei:

```python
info["quantidade"] -= quantidade
```

Essa instrução reduz a quantidade disponível no estoque após uma compra válida.

Como `info` representa o dicionário interno do produto, a alteração também modifica os dados armazenados originalmente em `produtos`.

Sem essa atualização, o programa continuaria apresentando as quantidades iniciais do estoque, mesmo após realizar compras.

## Como executar

Dentro da pasta do projeto, abra o terminal e execute:

```bash
py estoque.py
```

## Objetivo de aprendizagem

Este projeto faz parte da minha jornada de aprendizado em Python, com foco no desenvolvimento da lógica de programação e na construção de soluções que simulam situações reais.

O principal desafio foi trabalhar com validações, tratamento de erros, controle de laços de repetição e atualização de dados durante a execução do programa.