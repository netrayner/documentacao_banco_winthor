# 📊 Tabela: PCLOGEVENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | idenficador incremental | CHAVE PRIMÁRIA (PK) | — |
| CODEXECUCAO | VARCHAR2(80) | código único de execução | OPERACIONAL | — |
| CODMODULO | VARCHAR2(64) | identificador do módulo de execução | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(3) | codigo da filial processada | OPERACIONAL | — |
| CODOPCAO | VARCHAR2(32) | código da opção processada | OPERACIONAL | — |
| STATUS | VARCHAR2(32) | Status de execução | OPERACIONAL | — |
| TIPO | VARCHAR2(32) | tipo da execução | OPERACIONAL | — |
| TENTATIVA | NUMBER(2,0) | número da tentativa de execução | OPERACIONAL | — |
| DATALOG | TIMESTAMP(6) | data do evento | OPERACIONAL | — |
| MOTIVO | VARCHAR2(256) | motivo de erro da execução | OPERACIONAL | — |
| DADOSORIGINAIS | CLOB | dados iniciais do evento | OPERACIONAL | — |
| DADOSTRATADOS | CLOB | dados processados do evento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
