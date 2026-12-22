# 📊 Tabela: PCCONTROLETRIBUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| TRANSACAO | NUMBER(10,0) | Número da transação | CHAVE PRIMÁRIA (PK) | — |
| OPERACAO | VARCHAR2(2) | Tipo da operação | CHAVE PRIMÁRIA (PK) | — |
| ID_IMPOSTO | VARCHAR2(50) | Identificador do Imposto | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(2) | Resultado da operação realizada | OPERACIONAL | — |
| DT_MOVIMENTO | DATE | Data da movimentação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
