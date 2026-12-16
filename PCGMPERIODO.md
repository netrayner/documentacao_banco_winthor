# 📊 Tabela: PCGMPERIODO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do período | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Descrição do período | OPERACIONAL | — |
| PERIODICIDADE | VARCHAR2(1) | Periodo mensal ou diário | OPERACIONAL | — |
| NUMEROMESES | NUMBER(2,0) | Quantidade de meses | OPERACIONAL | — |
| MES | NUMBER(2,0) | Número do mês inicial do período | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do período | OPERACIONAL | — |
| DATAEXCLUSAO | DATE | Data da exclusão | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Filial do período | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
