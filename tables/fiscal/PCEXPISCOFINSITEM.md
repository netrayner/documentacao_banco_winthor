# 📊 Tabela: PCEXPISCOFINSITEM

> **Descrição (Oracle):** Gravar as exceções PIS/COFINS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEXCECAO | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOVIMENTACAO | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| SUFRAMA | VARCHAR2(1) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| TIPOPESSOA | VARCHAR2(1) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERPIS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| CODSITTRIBPISCOFINSDEV | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLPISLIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCOFINSLIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
