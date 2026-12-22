# 📊 Tabela: PCETQFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Codigo do fornecedor | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| DESCRICAO | VARCHAR2(100) | Descrição para identificação do usuário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
