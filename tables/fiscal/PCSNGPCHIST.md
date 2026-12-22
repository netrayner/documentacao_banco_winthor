# 📊 Tabela: PCSNGPCHIST

> **Descrição (Oracle):** Histórico do processamento do SNGPC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| DTOPER | DATE | Data da Operação | CHAVE PRIMÁRIA (PK) | — |
| SEQOPER | NUMBER(2,0) | Sequência da Operação | CHAVE PRIMÁRIA (PK) | — |
| TIPOPER | VARCHAR2(1) | Tipo de Operação [M-Movimentações;C-Confirmação Inventário;F-Finalização Inventário] | OPERACIONAL | — |
| DTINIMOV | DATE | Data Inicial das Movimentações | OPERACIONAL | — |
| DTFINMOV | DATE | Data Final das Movimentações | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matrícula do usuário responsável pelo processamento do SNGPC | OPERACIONAL | — |
| STATUSXML | NUMBER(1,0) | Status do XML [1-Gerado Arquivo] | OPERACIONAL | — |
| NOMEARQXML | VARCHAR2(50) | Nome do Arquivo XML | OPERACIONAL | — |
| DTEXP | DATE | Data Exportação | OPERACIONAL | — |
| SEQEXP | NUMBER(10,0) | Sequência de Exportação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
