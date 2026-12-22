# 📊 Tabela: PCCADGIFTCARD

> **Descrição (Oracle):** Tabela de cadastro de cartões de presente, que serão vendidos na frente de loja.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMGIFTCARD | NUMBER(25,0) | Número do cartão de presente (giftcard). | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente do cartão de presente (giftcard). | OPERACIONAL | — |
| DTVALIDADE | DATE | Data limite de validade do cartão. Data de vencimento. | OPERACIONAL | — |
| DTINATIVO | DATE | Data de inativação do cartão. | OPERACIONAL | — |
| MOTIVOINATIVO | VARCHAR2(100) | Motivo da inativação do cartão. | OPERACIONAL | — |
| CODFUNCATIVO | NUMBER(8,0) | Registra o código do operador que realizou a ativação. | OPERACIONAL | — |
| FIXO | VARCHAR2(1) | Identificador de fixo/variável referente ao valor de venda do cartão. | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor de venda do cartão. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do cartão: (A)TIVO,(I)NATIVO ou (D)ISPONÍVEL. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data em que o cartão foi cadastrado. | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Identificador de tipo de consumidor, se é do tipo consumidor final. | OPERACIONAL | — |
| DTATIVO | DATE | Data da Ativação do Cartão GIFTCARD | OPERACIONAL | — |
| CODCONTAGERENCIAL | NUMBER(10,0) | Conta padrão para lançamento de premiação em Gift Card à colaboradores. | OPERACIONAL | — |
| WEB | VARCHAR2(1) | Origem da gravação do Gift Card | OPERACIONAL | — |
| NUMPEDHUB | VARCHAR2(50) | Identificador do pedido Web | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
