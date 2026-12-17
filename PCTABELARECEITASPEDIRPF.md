# 📊 Tabela: PCTABELARECEITASPEDIRPF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| CODTIPORENDIMENTO | NUMBER(22,0) | Código da natureza do rendimento | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Natureza de rendimento | OPERACIONAL | — |
| RESIDENCIA_EXTERIOR | VARCHAR2(1) | Residência fiscal no exterior | OPERACIONAL | — |
| TRIBUTO | VARCHAR2(10) | Imposto aplicado | OPERACIONAL | — |
| CODIGO_RECEITA | NUMBER(22,0) | Código de receita | OPERACIONAL | — |
| PERIODO_APURACAO | VARCHAR2(10) | Período de apuração | OPERACIONAL | — |
| DTINIVIGENCIA | DATE | Data início da vigência | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Data de fim da vigência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
