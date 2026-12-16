# 📊 Tabela: PCLOGNUMEROSERIE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | CODIGO DA FILIAL | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | CODIGO DO PRODUTO | OPERACIONAL | — |
| DATA | DATE | Data de cadastro | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | NUMERO DO LOTE | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(60) | NUMERO DE SERIE | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | BLOQUEIO ATUAL | OPERACIONAL | — |
| BLOQUEIOANT | VARCHAR2(1) | BLOQUEIO ANTERIOR | OPERACIONAL | — |
| AVARIA | VARCHAR2(1) | Avaria atual | OPERACIONAL | — |
| AVARIAANT | VARCHAR2(1) | Avaria anterior | OPERACIONAL | — |
| RESERVADA | VARCHAR2(1) | Reserva atual | OPERACIONAL | — |
| RESERVADAANT | VARCHAR2(1) | Reserva anterior | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(80) | Rotina de cadastro | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário de cadastro\t | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
