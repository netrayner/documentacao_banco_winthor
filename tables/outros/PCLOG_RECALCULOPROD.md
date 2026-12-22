# 📊 Tabela: PCLOG_RECALCULOPROD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial para recalculo | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto a ser recalculado | OPERACIONAL | — |
| DTLOG | DATE | Data da inserção do registro na tabela de log | OPERACIONAL | — |
| DTRECALCULO | DATE | Data em que o registro foi incluído na tabela | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data em que o registro foi incluido na tabela PCRECALCULOPROD | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade do item | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(1) | Tipo de registro de venda | OPERACIONAL | — |
| ATUALIZADO507 | VARCHAR2(1) | Indica se o registro já foi recalculado pela 507 | OPERACIONAL | — |
| DTDELETE | DATE | Data da remoção do registro da tabela PCRECALCULOPROD | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Aplicação que executou a operação | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Estação que executou a operação | OPERACIONAL | — |
| USUARIO | VARCHAR2(64) | Usuário que executou a operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
