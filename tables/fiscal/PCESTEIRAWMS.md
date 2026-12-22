# 📊 Tabela: PCESTEIRAWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código da Esteira. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição da Esteira | OPERACIONAL | — |
| ROTA | NUMBER(4,0) | Rota da Esteira | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro da esteira. | OPERACIONAL | — |
| CODFUNCALTER | NUMBER(8,0) | Código do usuário que fez a última alteração do reg. da esteira. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de Exclusão do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
