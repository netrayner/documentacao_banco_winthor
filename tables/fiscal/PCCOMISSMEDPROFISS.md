# 📊 Tabela: PCCOMISSMEDPROFISS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOCOMISS | VARCHAR2(1) | Tpo de Comissão [F-Fornecedor; M-Marca] | CHAVE PRIMÁRIA (PK) | — |
| CODCOMISS | NUMBER(9,0) | Código da Comissão para o Tipo de Comissão informado | CHAVE PRIMÁRIA (PK) | — |
| PERCOMISS | NUMBER(8,4) | Percentual de Comissão | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Funcionário cadastro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data Cadastro | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Funcionário última alteração | OPERACIONAL | — |
| DTULTALT | DATE | Data últ. Alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
