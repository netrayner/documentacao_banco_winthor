# 📊 Tabela: PCPLANOCONTASPED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLANOCONTA_SPED | NUMBER(7,0) | Indica o código do plano contas SPED. | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA_SPED | VARCHAR2(20) | Indica o código da conta SPED. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Indica a descrição da conta. | OPERACIONAL | — |
| ORIENTACOES | VARCHAR2(1000) | Indica a especificação sobre a utilizaade da conta. | OPERACIONAL | — |
| DTINICIO | DATE | Data inicial. | OPERACIONAL | — |
| DTFIM | DATE | Data final. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
