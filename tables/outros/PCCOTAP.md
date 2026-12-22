# 📊 Tabela: PCCOTAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPESQUISA | NUMBER(10,0) | Número da pesquisa de cotação. | CHAVE PRIMÁRIA (PK) | — |
| CODCONCOR | VARCHAR2(4) | Código do concorrente participante. | CHAVE PRIMÁRIA (PK) | [PCCONCOR](PCCONCOR.md) |
| DTCADASTRO | DATE | Data de cadastro. | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Código do funcionário que cadastrou. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
