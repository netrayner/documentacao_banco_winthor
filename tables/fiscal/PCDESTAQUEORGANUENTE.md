# 📊 Tabela: PCDESTAQUEORGANUENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDDESTAQUE | VARCHAR2(8) | Código do Orgãos Anuentes | CHAVE PRIMÁRIA (PK) | [PCDESTAQUE](PCDESTAQUE.md) |
| CODORGAOANUENTE | VARCHAR2(8) | Descrição do Orgãos Anuentes | CHAVE PRIMÁRIA (PK) | [PCORGAOANUENTE](../outros/PCORGAOANUENTE.md) |
| DTCADASTRO | DATE | Data do Vinculo | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário que fez o finculo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
