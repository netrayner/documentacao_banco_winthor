# 📊 Tabela: PCCOMPOSICAOPRODBENEFIC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto beneficiado | CHAVE PRIMÁRIA (PK) | — |
| CODINSUMO | NUMBER(6,0) | Código do Insumo | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(14,8) | Quantidade | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Valor unitário do insumo | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada. | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data cadastro | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código usuário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
