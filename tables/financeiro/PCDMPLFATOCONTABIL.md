# 📊 Tabela: PCDMPLFATOCONTABIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDMPL | NUMBER(10,0) | Código DMPL | CHAVE PRIMÁRIA (PK) | [PCDMPL](../outros/PCDMPL.md) |
| CODFATOCONTABIL | VARCHAR2(20) | Código Fato Contábil | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Ativo | OPERACIONAL | — |
| TOTALIZADOR | VARCHAR2(1) | Define se a fato contábil é de totalização | OPERACIONAL | — |
| ORDEM | NUMBER(5,0) | Ordem dos fatos contábeis a serem seguidos na estrutura automática | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
