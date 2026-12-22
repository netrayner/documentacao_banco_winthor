# 📊 Tabela: PCLOGALTORDEMSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina que realizou a operação | OPERACIONAL | — |
| COLUNA | VARCHAR2(30) | Coluna da tabela alterada | OPERACIONAL | — |
| VALORNUM | NUMBER(22,8) | Valor númerico atual | OPERACIONAL | — |
| VALORNUMANT | NUMBER(22,8) | Valor numérico anterior | OPERACIONAL | — |
| VALORALFA | VARCHAR2(2000) | Valor alfanumerico atual | OPERACIONAL | — |
| VALORALFAANT | VARCHAR2(2000) | Valor alfanumerico anterior | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(100) | Observações do log | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Maquina que realizou a operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
