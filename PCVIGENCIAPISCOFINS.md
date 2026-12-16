# 📊 Tabela: PCVIGENCIAPISCOFINS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| DATAINI | DATE | Data inicial | CHAVE PRIMÁRIA (PK) | — |
| DATAFIN | DATE | Data Final | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOVIMENTACAO | VARCHAR2(2) | Tipo de entrada | CHAVE PRIMÁRIA (PK) | — |
| CODFISCAL | NUMBER(8,0) | CFOP | CHAVE PRIMÁRIA (PK) | — |
| SUFRAMA | VARCHAR2(1) | Suframa | CHAVE PRIMÁRIA (PK) | — |
| TIPOPESSOA | VARCHAR2(1) | Tipo de Pessoa | CHAVE PRIMÁRIA (PK) | — |
| PERPIS | NUMBER(12,4) | %PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | %COFINS | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | PIS/COFINS Retido | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Sit.Tributária de PIS/COFINS Ent. | OPERACIONAL | — |
| CODSITTRIBPISCOFINSDEV | NUMBER(3,0) | Sit.Tributária de PIS/COFINS Dev. | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor de Pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS Litragem | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Base PIS/COFINS | OPERACIONAL | — |
| VLPISLIT | NUMBER(18,6) | Valor de PIS Litragem | OPERACIONAL | — |
| VLCOFINSLIT | NUMBER(18,6) | Valor de COFINS Litragem | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Gera Base PIS/COFINS sem Alíquota | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
