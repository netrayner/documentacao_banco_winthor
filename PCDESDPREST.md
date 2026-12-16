# 📊 Tabela: PCDESDPREST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Chave de ligação deste registro com a PCPREST. | CHAVE PRIMÁRIA (PK) | — |
| PREST | VARCHAR2(2) | Chave de ligação deste registro com a PCPREST. | CHAVE PRIMÁRIA (PK) | — |
| CODCOB | VARCHAR2(4) | Cópia do campo PCPREST.CODCOB da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| DTCXMOT | DATE | Cópia do campo PCPREST.DTCXMOT da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| DTFECHA | DATE | Cópia do campo PCPREST.DTFECHA da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| DTBAIXA | DATE | Cópia do campo PCPREST.DTBAIXA da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| DTLANCCH | DATE | Cópia do campo PCPREST.DTLANCCH da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Cópia do campo PCPREST.NUMAGENCIA da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| NUMCHEQUE | NUMBER(8,0) | Cópia do campo PCPREST.NUMCHEQUE da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| NUMCONTACORRENTE | NUMBER(10,0) | Cópia do campo PCPREST.NUMCONTACORRENTE da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| DTCXMOTHHMMSS | DATE | Cópia do campo PCPREST.DTCXMOTHHMMSS da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| HORAFECHA | NUMBER(2,0) | Cópia do campo PCPREST.HORAFECHA da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| MINUTOFECHA | NUMBER(2,0) | Cópia do campo PCPREST.MINUTOFECHA da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| CODFUNCCXMOT | NUMBER(8,0) | Cópia do campo PCPREST.CODFUNCCXMOT da tabela PCPREST que é sobrescrito no processo de desdobramento. | OPERACIONAL | — |
| OPERACAODESD | VARCHAR2(40) | Campo usado para identificar se o desdobramento é um desdobramento normal ou a maior (1228) | OPERACIONAL | — |
| QTREPLICAS | NUMBER(22,0) | Campo usado pelo processo de cancelar desdobramento para saber quantas vezes o processo foi feito | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
