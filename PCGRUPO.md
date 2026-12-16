# 📊 Tabela: PCGRUPO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| GRUPO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| RESTRINGIRNOBALANCETE | VARCHAR2(1) | Campo que define a restricao de apresentacao do grupo de conta no balancete (rotina 124) | OPERACIONAL | — |
| USACONTACONTABIL | VARCHAR2(1) | Campo que define se será obrigatório informar conta contábil na criação da conta. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
