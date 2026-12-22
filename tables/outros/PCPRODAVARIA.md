# 📊 Tabela: PCPRODAVARIA

> **Descrição (Oracle):** Tabela de produtos avariados pela rotina 1182

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Cód. da filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Cód. Prod | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Cód. Fornecedor | OPERACIONAL | — |
| DATA | DATE | Data da avaria | OPERACIONAL | — |
| CODMOTIVOAVARIA | NUMBER(4,0) | Cód. Motivo avaria | OPERACIONAL | — |
| QT | NUMBER(20,6) | Qt. Avariada | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(40) | Numero de lote | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de saída | OPERACIONAL | — |
| CODGRUPO | NUMBER(6,0) | Cód. Grupo de avaria | OPERACIONAL | — |
| NUMVERBA | NUMBER(6,0) | Número da verba | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Cód. Funcinario | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(40) | Rotina de lançamento | OPERACIONAL | — |
| ESTACAO | VARCHAR2(30) | Estação que efetivou a avaria | OPERACIONAL | — |
| QTORIGINAL | NUMBER(20,6) | Quantidade original de entrada. | OPERACIONAL | — |
| CODAVARIA | NUMBER(8,0) | Código da entrada de avaria | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
