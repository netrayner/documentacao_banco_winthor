# 📊 Tabela: PCFILIALPRIORIDADE

> **Descrição (Oracle):** Tabela que guardar os dados de definição de Prioridade de Atendimento da Filial Destino

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial Origem | OPERACIONAL | — |
| CODFILIALDESTINO | VARCHAR2(2) | Código da Filial Destino | OPERACIONAL | — |
| PRIORIDADE | NUMBER(2,0) | Prioridade de Atendimento da Filial Destino | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
