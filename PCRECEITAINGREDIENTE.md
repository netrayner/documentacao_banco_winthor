# 📊 Tabela: PCRECEITAINGREDIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto produzido | CHAVE PRIMÁRIA (PK) | — |
| CODMATERIAPRIMA | NUMBER(10,0) | Código do produto de materia prima | CHAVE PRIMÁRIA (PK) | — |
| QTNECESSARIA | NUMBER(22,6) | Quantidade necessária para a produção | OPERACIONAL | — |
| PRCNECESSARIA | NUMBER(22,6) | Percentual que a produto representa na receita | OPERACIONAL | — |
| VLUNITARIO | NUMBER(22,6) | Valor unitário do produto | OPERACIONAL | — |
| ETAPA | VARCHAR2(15) | Etapa da produção que o produto e utilizado | CHAVE PRIMÁRIA (PK) | — |
| QTFRAGMENTADA | NUMBER(22,6) | Quantidade fragmentada | OPERACIONAL | — |
| PRODUTOPRINCIPAL | VARCHAR2(1) | Valida se o produto e a base principal da receita | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
