# 📊 Tabela: PCGIRODIAMEMORIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(10,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | CHAVE PRIMÁRIA (PK) | — |
| JSON | CLOB | Memória de cálculo completa em JSON | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora do momento da gravação da memoria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
