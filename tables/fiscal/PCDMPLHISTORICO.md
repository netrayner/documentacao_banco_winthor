# 📊 Tabela: PCDMPLHISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDMPL | NUMBER(10,0) | Código DMPL - Está coluna foi descontinuada, devido falha de modelagem, o Histórico de DMPL é disponível a todas as DMPL, e não a cada uma. | CHAVE ESTRANGEIRA (FK) | [PCDMPL](../outros/PCDMPL.md) |
| CODHIST | VARCHAR2(20) | Código Histórico | CHAVE PRIMÁRIA (PK) | — |
| HISTORICO | VARCHAR2(100) | Descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
