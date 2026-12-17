# 📊 Tabela: PCCORTEVENDAASSISTIDA

> **Descrição (Oracle):** Tabela para armazenar os produtos de venda assistida cujo tipo de entrega seja Retira imediata e que não tenham sido conferidos no chekout,

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Campo para armazenar o número do pedido de venda assistida que sofreu exclusão de produtos. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Campo para armazenar o código do produto excluído. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Campo para armazenar o número da seqüência do produto excluído. | OPERACIONAL | — |
| QT | NUMBER(20,6) | Campo para armazenar quantidade do produto excluído. | OPERACIONAL | — |
| DATA | DATE | Campo para armazenar data e hora da exclusão do produto. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Campo para armazenar código do funcionário responsável pela exclusão. | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Campo para armazenar preço de venda do produto excluído. | OPERACIONAL | — |
| DTPEDIDO | DATE | Campo para armazenar data do pedido que sofreu exclusão. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Campo para armazenar código da filial do pedido que sofreu exclusão. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Campo para armazenar código do cliente do pedido que sofreu exclusão. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Campo para armazenar código do vendedor do pedido que sofreu exclusão. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
