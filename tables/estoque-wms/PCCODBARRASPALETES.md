# 📊 Tabela: PCCODBARRASPALETES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código único para o código de barras | CHAVE PRIMÁRIA (PK) | — |
| CODIGOBARRAS | VARCHAR2(80) | Código de barras do palete | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data do cadastro | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(6,0) | Código do funcionário que cadastrou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
