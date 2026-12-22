# 📊 Tabela: PCTRIBENTPROD

> **Descrição (Oracle):** Tabela de tributação de entrada por produto / figura tributária.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial de entrada do produto | CHAVE PRIMÁRIA (PK) | — |
| UFORIGEM | VARCHAR2(2) | UF de origem do produto | CHAVE PRIMÁRIA (PK) | — |
| TIPOFORNEC | VARCHAR2(1) | Tipo do fornecedor | CHAVE PRIMÁRIA (PK) | — |
| CODFIGURA | NUMBER(8,0) | Código da figura tributária | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da figura tributária para cálculo do PIS/COFINS | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](../fiscal/PCEXPISCOFINS.md) |
| CODFUNCCAD | NUMBER(8,0) | Código do Empregado que Cadastrou | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação Tributação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
