# 📊 Tabela: PCCOMISSMEDREDE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODREDE | NUMBER(4,0) | Código da Rede de Clientes | CHAVE PRIMÁRIA (PK) | — |
| PERCINCIDPMC | NUMBER(8,4) | Percentual de Incidência sobre o PMC | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Funcionário cadastro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data Cadastro | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Funcionário última alteração | OPERACIONAL | — |
| DTULTALT | DATE | Data últ. Alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
