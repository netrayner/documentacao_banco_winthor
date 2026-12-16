# 📊 Tabela: PCTRIBVENDAUF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRIBVENDAUF | NUMBER(6,0) | Código de tributação de venda por UF | CHAVE PRIMÁRIA (PK) | — |
| CODNCMEX | VARCHAR2(20) | Código NCM+Ex | CHAVE ESTRANGEIRA (FK) | [PCNCM](PCNCM.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial de origem | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](PCFILIAL.md) |
| UFDESTINO | VARCHAR2(2) | Estado de destino | CHAVE ESTRANGEIRA (FK) | [PCESTADO](PCESTADO.md) |
| CODST | NUMBER(4,0) | Código do ST | CHAVE ESTRANGEIRA (FK) | [PCTRIBUT](PCTRIBUT.md) |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da tributação do PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCTRIBPISCOFINS](PCTRIBPISCOFINS.md) |
| DTINCLUSAO | DATE | Data de Inclusão | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(4,0) | Código do funcionario inclusão | OPERACIONAL | — |
| ROTINAINCLUSAO | VARCHAR2(30) | Rotina de inclusão | OPERACIONAL | — |
| DTULTALT | DATE | Data de última alteração | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(4,0) | Código do funcionario última alteração | OPERACIONAL | — |
| ROTINAULTALT | VARCHAR2(30) | Rotina de última alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
