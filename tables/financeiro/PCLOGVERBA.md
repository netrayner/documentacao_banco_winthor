# 📊 Tabela: PCLOGVERBA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER | Grava o sequencial da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| TABELA | VARCHAR2(30) | Tabela que sofreu alteração | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Número da verba movimentada | OPERACIONAL | — |
| OBJETOALTERADO | CLOB | Grava os dados da tabela alterada em formato JSON | OPERACIONAL | — |
| DATAINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Máquina que executou a alteração | OPERACIONAL | — |
| ROTINA | VARCHAR2(64) | Rotina que executou a alteração | OPERACIONAL | — |
| USUARIO | VARCHAR2(30) | Usuário que executou a alteração | OPERACIONAL | — |
| SITUACAO | VARCHAR2(20) | Tipo de comando executado (INCLUSAO, EXCLUSAO, ALTERACAO) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
