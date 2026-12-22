# 📊 Tabela: PCSALDODEVOLUCAOTECHFIN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero da Transação de Saída | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação | OPERACIONAL | — |
| VALORDEVOLUCAO | NUMBER(12,2) | Valor da Devolução | OPERACIONAL | — |
| DTDEVOLUCAO | TIMESTAMP(6) | Data e Hora do processamento da Devolução | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da Transação de Entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
