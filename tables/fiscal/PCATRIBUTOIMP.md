# 📊 Tabela: PCATRIBUTOIMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODATRIBUTO | VARCHAR2(20) | Código do Atributo | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição do Atributo | OPERACIONAL | — |
| CODNVE | VARCHAR2(20) | Código da especificação | CHAVE PRIMÁRIA (PK) | [PCNVEIMPORTACAO](../compras/PCNVEIMPORTACAO.md) |
| DTCADASTRO | DATE | Data do Vinculo | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário Cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
