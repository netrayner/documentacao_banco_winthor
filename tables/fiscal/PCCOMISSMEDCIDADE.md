# 📊 Tabela: PCCOMISSMEDCIDADE

> **Descrição (Oracle):** Tabela de Cidades Atendidas pelos Profissionais de Propaganda MED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOCAD | VARCHAR2(1) | Tipo de Cadastro da Cidade [I-Inclusão;E-Exceção] | CHAVE PRIMÁRIA (PK) | — |
| CODCIDADE | NUMBER(6,0) | Código da Cidade no IBGE | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(6,0) | Código do Usuário | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Funcionário cadastro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data Cadastro | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(8,0) | Funcionário última alteração | OPERACIONAL | — |
| DTULTALT | DATE | Data últ. Alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
