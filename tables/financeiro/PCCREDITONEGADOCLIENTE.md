# 📊 Tabela: PCCREDITONEGADOCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(9,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | — |
| DATAHORAINCLUSAO | DATE | Data e hora da inclusão | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(10,2) | Valor | OPERACIONAL | — |
| MOTIVO | VARCHAR2(2000) | Motivo | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Funcionário inclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
