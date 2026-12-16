# 📊 Tabela: PCEXCECAOPISCOFINSVIGENCIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEXCECAO | NUMBER(8,0) | Código Exceção | CHAVE PRIMÁRIA (PK) | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código Tribut. PIS/COFINS | OPERACIONAL | — |
| DTINICIO | DATE | Data inicial de vingência | CHAVE PRIMÁRIA (PK) | — |
| DTFINAL | DATE | Data final de vingência | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(2) | Tipo ST | OPERACIONAL | — |
| VALOR | VARCHAR2(10) | Valor Excessão PIS/COFINS | OPERACIONAL | — |
| CODEXCFIGTRIB | NUMBER(4,0) | C?digo da Exceção da Figura Tributária. | OPERACIONAL | — |
| TIPO2 | VARCHAR2(10) | Segundo Tipo | OPERACIONAL | — |
| VALOR2 | VARCHAR2(10) | Segundo Valor | OPERACIONAL | — |
| TIPO3 | VARCHAR2(10) | Terceiro Tipo | OPERACIONAL | — |
| VALOR3 | VARCHAR2(10) | Terceiro Valor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
