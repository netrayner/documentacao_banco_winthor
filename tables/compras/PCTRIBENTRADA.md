# 📊 Tabela: PCTRIBENTRADA

> **Descrição (Oracle):** Tabela tributação por figura tributária na entrada

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NCM | VARCHAR2(20) | Nomeclatura Comum do Mercosul. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | [PCFILIAL](../core/PCFILIAL.md) |
| UFORIGEM | VARCHAR2(2) | UF de origem. | CHAVE PRIMÁRIA (PK) | [PCESTADO](../fiscal/PCESTADO.md) |
| TIPOFORNEC | VARCHAR2(1) | Tipo do fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| CODFIGURA | NUMBER(8,0) | Código figura tributária. | CHAVE ESTRANGEIRA (FK) | [PCTRIBFIGURA](../fiscal/PCTRIBFIGURA.md) |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da figura tributária para cálculo do PIS/COFINS | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](../fiscal/PCEXPISCOFINS.md) |
| CODFUNCCAD | NUMBER(8,0) | Código do Empregado que Cadastrou | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação Tributação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
