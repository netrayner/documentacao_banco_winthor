# 📊 Tabela: PCBINCARTAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBINCARTAO | NUMBER(9,0) | Chave primária | CHAVE PRIMÁRIA (PK) | — |
| NROBININICIAL | NUMBER(9,0) | Número do BIN do cartão inicial | OPERACIONAL | — |
| NROBINFINAL | NUMBER(9,0) | Número do BIN do cartão final | OPERACIONAL | — |
| CODREDE | VARCHAR2(5) | Código da rede do cartão | OPERACIONAL | — |
| CODBANDEIRA | VARCHAR2(6) | Código da bandeira do cartão | OPERACIONAL | — |
| TIPO | NUMBER(2,0) | 0 - cartão crédito, 1 - cartão débito, 3 - cartão alimentação, 4 - cartão refeição, 5 - cartão fidelidade, 6 - cartão tipo voucher, 7 - cartão benefício, 8 - cartão combustível, 99 - outros tipos | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da exclusão do cartão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
