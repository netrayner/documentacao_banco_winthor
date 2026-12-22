# 📊 Tabela: PCMONITORBANCO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMONITOR | NUMBER(10,0) | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(250) | Descrição de identificação do monitoramento | OPERACIONAL | — |
| DATA | DATE | Data do início do monitoramento | OPERACIONAL | — |
| CODFUNCMONITOR | NUMBER(8,0) | Código do funcionário que inciou o monitoramento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
