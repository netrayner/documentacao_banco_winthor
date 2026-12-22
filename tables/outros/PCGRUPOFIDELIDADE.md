# 📊 Tabela: PCGRUPOFIDELIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPOFIDELIDADE | NUMBER(9,0) | Código Identificador do grupo de Fidelidade | CHAVE PRIMÁRIA (PK) | — |
| GRUPOFIDELIDADE | VARCHAR2(200) | Descrição do Grupo de Fidelidade | OPERACIONAL | — |
| UTILIZACASHBACK | VARCHAR2(1) | Flag para informar se grupo utiliza processo de cashback | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
