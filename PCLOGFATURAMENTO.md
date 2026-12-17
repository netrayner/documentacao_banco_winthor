# 📊 Tabela: PCLOGFATURAMENTO

> **Descrição (Oracle):** Tabela de logs de processos do Faturamento

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOG | NUMBER(10,0) | Código do registro da tabela | CHAVE PRIMÁRIA (PK) | — |
| DATAHORA | DATE | Data / hora do log | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| PROCESSO | VARCHAR2(30) | Processo identificador do registro de log | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do usuário responsável pelo log | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial, para processos que utilizam intervalo | OPERACIONAL | — |
| DTFINAL | DATE | Data final, para processos que utilizam intervalo | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Maquina onde o log do processo foi capturado | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal onde o log do processo foi capturado | OPERACIONAL | — |
| OSUSER | VARCHAR2(100) | Usuario do sistema operacional | OPERACIONAL | — |
| CODIGOIDENTIFICADOR | NUMBER(10,0) | Codigo identificador do log, usado para encontrar log especifico (ex: numtransvenda) | OPERACIONAL | — |
| LOG | CLOB | Arquivo ou pilha de log | OPERACIONAL | — |
| TIPOLOG | VARCHAR2(10) | Identifica o tipo do log (ERROR, INFO, DEBUG, WARN) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
