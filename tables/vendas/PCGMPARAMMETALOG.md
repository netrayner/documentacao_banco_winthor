# 📊 Tabela: PCGMPARAMMETALOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do log | CHAVE PRIMÁRIA (PK) | — |
| CODPARAMMETA | NUMBER(10,0) | Código da parametrização da meta | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMMETA](PCGMPARAMMETA.md) |
| SITUACAO | VARCHAR2(1) | Situação da meta 'I' iniciada ou 'F' finalizada | OPERACIONAL | — |
| DATA | DATE | Data da gravação do log | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuario logado no sistema | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
