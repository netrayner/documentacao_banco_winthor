# 📊 Tabela: PCFISCALLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOG | NUMBER(10,0) | Código do registro da tabela | CHAVE PRIMÁRIA (PK) | — |
| DATAHORA | DATE | Data / hora do log | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| PROCESSO | VARCHAR2(30) | Processo identificador do registro de log | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do usuário responsável pelo log | OPERACIONAL | — |
| ROTINA | VARCHAR2(48) | Rotina onde o log foi processado | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial, para processos que utilizam intervalo | OPERACIONAL | — |
| DTFINAL | DATE | Data final, para processos que utilizam intervalo | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Máquina onde o log do processo foi capturado | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal onde o log do processo foi capturado | OPERACIONAL | — |
| OSUSER | VARCHAR2(100) | Usuário do sistema operacional | OPERACIONAL | — |
| CODIGOIDENTIFICADOR | NUMBER(10,0) | Código identificador do log | OPERACIONAL | — |
| LOG | CLOB | Arquivo ou pilha de log | OPERACIONAL | — |
| TIPOLOG | VARCHAR2(100) | Tipo do log | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
