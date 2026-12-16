# 📊 Tabela: PCLOGDESBLOQUEIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTDESBLOQUEIO | DATE | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CODFUNCDESBLOQUEIO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTDESBLOQUEADA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| QTBLOQUEADAANT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ESTDISPZERADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMLANC | NUMBER(8,0) | Contém o número do lançamento de liberação através das rotinas PCFAR1613 / PCINF1667. | OPERACIONAL | — |
| NUMCERTIFICADO | VARCHAR2(15) | Número do Certificado. | OPERACIONAL | — |
| OBSANALISE | VARCHAR2(2) | Observação da Análise. | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(50) | Nome do programa. | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Contém o código motivo desbloqueio. | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Indica a quantidade de produto que foi bloqueado a partir do estoque disponível. | OPERACIONAL | — |
| QTDESBLOQUEADAANT | NUMBER(20,6) | Indica a quantidade Bloqueada anteriormente. | OPERACIONAL | — |
| QTINDENIZ | NUMBER(20,6) | Indica a quantidade de produto que foi colocado como avaria. | OPERACIONAL | — |
| QTINDENIZANT | NUMBER(20,6) | Indica a quantidade de produto que foi colocado como avaria anteriormente. | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Numero de transação gerada no WMS. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação de desbloqueio. | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Número do bônus | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
