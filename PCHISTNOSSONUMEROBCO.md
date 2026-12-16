# 📊 Tabela: PCHISTNOSSONUMEROBCO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data e hora da gravação | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Usuário que realizou a alteração | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Máquina do usuário que realizou a alteração | OPERACIONAL | — |
| ROTINA | VARCHAR2(100) | Rotina que realizou a alteração | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação da prest | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Valor da prest que alterou informação do nosso número | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Cliente associado a prest | OPERACIONAL | — |
| TIPO | VARCHAR2(20) | Tipo(Geração / Alteração) | OPERACIONAL | — |
| NOSSONUMEROANTIGO | VARCHAR2(30) | Valor do nosso número anterior | OPERACIONAL | — |
| NOSSONUMERONOVO | VARCHAR2(30) | Valor do nosso número atual | OPERACIONAL | — |
| NOSSONUMERO2ANTIGO | VARCHAR2(30) | Valor do nosso número anterior | OPERACIONAL | — |
| NOSSONUMERO2NOVO | VARCHAR2(30) | Valor do nosso número atual | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
