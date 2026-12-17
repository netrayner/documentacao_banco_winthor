# 📊 Tabela: PCLOGALTNUMEROSERIE

> **Descrição (Oracle):** Tabela de log para registrar edições realizadas nos números de série.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMSERIEANTERIOR | VARCHAR2(60) | Número de série anterior | OPERACIONAL | — |
| NUMSERIEATUAL | VARCHAR2(60) | Número de série atual | OPERACIONAL | — |
| DATAALT | DATE | Data e hora de alteração | OPERACIONAL | — |
| CODFUNCALT | NUMBER(8,0) | Funcionário que alterou o registro | OPERACIONAL | — |
| ROTINAALT | VARCHAR2(20) | Rotina responsável pela alteração | OPERACIONAL | — |
| ESTACAOALT | VARCHAR2(40) | Estação que efetuou a alteração do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
