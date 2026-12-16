# 📊 Tabela: PCPRODSIMIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODSIMIL | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTLANC | DATE | Sem descrição | OPERACIONAL | — |
| TIPOPROD | VARCHAR2(1) | Indica o tipo do produto. | OPERACIONAL | — |
| PRIORIDADE | NUMBER(4,0) | Indica a ordem de prioridade. | OPERACIONAL | — |
| TIPOTROCA | VARCHAR2(1) | Indica o tipo de troca na substituição automática. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Observação no momento de relacionar produto similar. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
