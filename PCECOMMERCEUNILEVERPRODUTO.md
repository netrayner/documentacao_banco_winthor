# 📊 Tabela: PCECOMMERCEUNILEVERPRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial que recebeu o cliente | CHAVE PRIMÁRIA (PK) | [PCFILIAL](PCFILIAL.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPRODUT](PCPRODUT.md) |
| DTINCLUSAO | DATE | Data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
