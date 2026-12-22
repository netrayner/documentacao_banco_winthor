# 📊 Tabela: PCTRIBVENDAREGIAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRIBVENDAREGIAO | NUMBER(6,0) | Código de tributação de venda por UF | CHAVE PRIMÁRIA (PK) | — |
| CODNCMEX | VARCHAR2(20) | Código NCM+Ex | CHAVE ESTRANGEIRA (FK) | [PCNCM](../fiscal/PCNCM.md) |
| NUMREGIAO | NUMBER(4,0) | Número da regiáo a qual a tributação estara vinculada | CHAVE ESTRANGEIRA (FK) | [PCREGIAO](../core/PCREGIAO.md) |
| CODST | NUMBER(4,0) | Código do ST | CHAVE ESTRANGEIRA (FK) | [PCTRIBUT](../fiscal/PCTRIBUT.md) |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da tributação do PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCTRIBPISCOFINS](../fiscal/PCTRIBPISCOFINS.md) |
| DTINCLUSAO | DATE | Data de Inclusão | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(4,0) | Código do funcionario inclusão | OPERACIONAL | — |
| ROTINAINCLUSAO | VARCHAR2(30) | Rotina de inclusão | OPERACIONAL | — |
| DTULTALT | DATE | Data de última alteração | OPERACIONAL | — |
| CODFUNCULTALT | NUMBER(4,0) | Código do funcionario última alteração | OPERACIONAL | — |
| ROTINAULTALT | VARCHAR2(30) | Rotina de última alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
