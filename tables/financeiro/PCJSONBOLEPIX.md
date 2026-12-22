# 📊 Tabela: PCJSONBOLEPIX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | TIMESTAMP(6) | Data geração log | OPERACIONAL | — |
| TIPO | VARCHAR2(12) | Tipo geração do log | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transação de venda | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação | OPERACIONAL | — |
| NOSSONUMBOLEPIX | NUMBER(14,0) | Nº de bolepix | OPERACIONAL | — |
| JSON | CLOB | Json gerado na API | OPERACIONAL | — |
| INFORETORNO | CLOB | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
