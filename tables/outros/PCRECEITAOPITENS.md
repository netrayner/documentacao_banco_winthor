# 📊 Tabela: PCRECEITAOPITENS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(10,0) | Código da ordem de produção | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto produzido | CHAVE PRIMÁRIA (PK) | — |
| QTAPRODUZIR | NUMBER(22,6) | Quantidade a ser produzida | OPERACIONAL | — |
| QTPRODUZIDO | NUMBER(22,6) | Quantidade produzido no final do processo | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| CODUSUARIOCAN | NUMBER(8,0) | Código do usuário que cancelou | OPERACIONAL | — |
| CICLO | NUMBER(4,0) | Ciclo de produção do produto | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
