# 📊 Tabela: PCPEDIVERBA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto que recebeu rebaixa | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número sequencial de inserção | CHAVE PRIMÁRIA (PK) | — |
| NUMVERBA | NUMBER(6,0) | Número da verba aplicada | CHAVE PRIMÁRIA (PK) | — |
| VLREBAIXACMV | NUMBER(18,6) | Valor da rebaixa de CMV aplicada no item | OPERACIONAL | — |
| DATA | DATE | Data da aplicação da rebaixa | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do pedido/item | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
