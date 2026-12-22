# 📊 Tabela: PCPRODFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCADASTRO | NUMBER(8,0) | Matricula do usuário | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do cadastro | OPERACIONAL | — |
| CODPRODFORNEC | VARCHAR2(20) | Código do produto no fornecedor | OPERACIONAL | — |
| DESCRICAOPRODFORNEC | VARCHAR2(40) | Descrição do produto no fornecedor | OPERACIONAL | — |
| QUALIFICADO | VARCHAR2(1) | Qualificado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
