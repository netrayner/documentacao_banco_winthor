# 📊 Tabela: PCOBSOP

> **Descrição (Oracle):** Tabela de Observações da Produção (PCOBSOP)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(8,0) | Número da OP. | OPERACIONAL | — |
| OBS | VARCHAR2(40) | Observações da OP. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Rotina responsável pelo lançamento. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário responsável lançamento da OBS. | OPERACIONAL | — |
| DATALANC | DATE | Data e Hora do Lançamento da OBS. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(100) | Gravar o tipo de operação do cancelamento, se foi da OP ou do Apontamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
