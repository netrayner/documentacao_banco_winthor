# 📊 Tabela: PCPRODUTOBS

> **Descrição (Oracle):** Tabela de Observação do Produto

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDOBS | NUMBER(8,0) | Código sequencial. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| TIPOOBS | VARCHAR2(2) | Tipo da observação. | OPERACIONAL | — |
| TEXTO | CLOB | Observação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
