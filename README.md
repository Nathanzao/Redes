# Exercícios e Trabalhos de Redes

Este repositório reúne implementações práticas e materiais produzidos para disciplinas de Redes de Computadores. Os exercícios usam sockets TCP/UDP em Python e incluem um trabalho de cálculo e divisão de sub-redes.

## Projetos encontrados

### Comunicação com sockets

O diretório `Trabalho 1/TCP` contém um servidor TCP e um cliente TCP. O servidor recebe textos pela porta 1200, inverte a mensagem e devolve o resultado ao cliente.

O diretório `Trabalho 1/UDP` contém um servidor UDP de exemplo. Já o `Trabalho 2/TCP` apresenta outra implementação de comunicação TCP.

### Cálculo de sub-redes

`Trabalho 3/IPsRedes.py` recebe um bloco IPv4 e divide-o em sub-redes conforme a quantidade de hosts de cada setor. O script calcula:

- endereço de rede;
- máscara;
- prefixo CIDR;
- endereço de broadcast;
- intervalo de endereços utilizáveis.

### Materiais adicionais

Há também um arquivo PDF do segundo trabalho, uma apresentação do terceiro trabalho e um documento de texto do trabalho final.

## Tecnologias

- Python;
- módulo padrão `socket`;
- IPv4;
- protocolos TCP e UDP;

## Executando o servidor TCP

Em um terminal:

```bash
cd "Trabalho 1/TCP"
python3 ServerTCP.py
```

Depois, execute o cliente correspondente em outro terminal. Para encerrar a sessão, envie `END`.

O cliente TCP precisa ser executado com o servidor ativo e na mesma máquina ou em uma máquina alcançável pela rede.

## Calculando as sub-redes

```bash
cd "Trabalho 3"
python3 IPsRedes.py
```

O script usa o bloco `172.20.10.0/23` e as demandas configuradas para Engenharia, Financeiro, Marketing e Visitantes.
