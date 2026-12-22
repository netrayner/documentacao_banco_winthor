# 📊 Tabela: PCCONFIGESTOQUEECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador gerado automaticamente | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | ID da filial ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| FAIXAINICIAL | NUMBER(18,3) | Faixa de preço inicial | OPERACIONAL | — |
| FAIXAFINAL | NUMBER(18,3) | Faixa de preço final | OPERACIONAL | — |
| PERCENTUALESTOQUE | NUMBER(6,3) | Percentual de estoque para a faixa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
