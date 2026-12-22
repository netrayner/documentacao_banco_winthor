# 📊 Tabela: PCGMMETAAPROV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do log | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data da inclusão | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário do sistema | OPERACIONAL | — |
| SITUACAO | VARCHAR2(2) | Situação da meta | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observação sobre o log | OPERACIONAL | — |
| CODMETA | NUMBER(10,0) | Código da meta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
