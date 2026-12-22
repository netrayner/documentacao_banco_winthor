# 📊 Tabela: PCVINCULOESPECIFICACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODNVE | VARCHAR2(20) | Código NVE | CHAVE PRIMÁRIA (PK) | [PCNVEIMPORTACAO](../compras/PCNVEIMPORTACAO.md) |
| CODATRIBUTO | VARCHAR2(20) | Código do Atributo | CHAVE PRIMÁRIA (PK) | [PCESPECIFICACAOIMP](PCESPECIFICACAOIMP.md) |
| CODESPECIFICACAO | VARCHAR2(20) | Código da Especificação | CHAVE ESTRANGEIRA (FK) | [PCESPECIFICACAOIMP](PCESPECIFICACAOIMP.md) |
| DTCADASTRO | DATE | Data do Vinculo | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário Cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
