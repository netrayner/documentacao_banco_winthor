# 📊 Tabela: PCFECHACXCEGO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOB | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Flag se a exportação ocorreu. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de Exportação para o Servidor. | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
