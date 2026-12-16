# 📊 Tabela: PCDESDMAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PROCESSO | VARCHAR2(200) | Indica o processo que gerou o desdobramento | OPERACIONAL | — |
| NUMTRANSVENDADEST | NUMBER(22,0) | Indica o numtransvenda de destino | OPERACIONAL | — |
| PRESTDEST | VARCHAR2(2) | Indica a prest de destino | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(22,0) | Inidica o numtransvenda de origem | OPERACIONAL | — |
| PRESTORIG | VARCHAR2(2) | Indica a prest de origem | OPERACIONAL | — |
| DTLANC | DATE | Data que aconteceu o desdobramento, da mesma forma que a PCDESD | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
