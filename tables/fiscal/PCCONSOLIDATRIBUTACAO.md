# 📊 Tabela: PCCONSOLIDATRIBUTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODST | NUMBER(4,0) | Figura tributária | CHAVE PRIMÁRIA (PK) | [PCTRIBUT](PCTRIBUT.md) |
| PERCALIQUOTA | NUMBER(8,4) | Percentual de aliquota | OPERACIONAL | — |
| PERCTRIBUTADO | NUMBER(8,4) | Percentual tributado | OPERACIONAL | — |
| PERCISENTO | NUMBER(8,4) | Percentual Isento | OPERACIONAL | — |
| PERCOUTRO | NUMBER(8,4) | Percentual outras despesas | OPERACIONAL | — |
| REDUCAOBASEST | VARCHAR2(1) | Reduz base de ST | OPERACIONAL | — |
| PERCACRESCBENFFIS | NUMBER(3,0) | Percentual acréscimo beneficio fiscal | OPERACIONAL | — |
| SITTRIBUT | NUMBER(3,0) | Situação tributária | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal - CFOP | OPERACIONAL | — |
| UFORIGEM | VARCHAR2(2) | Estado de origem | CHAVE PRIMÁRIA (PK) | — |
| UFDESTINO | VARCHAR2(2) | Estado de destino | CHAVE PRIMÁRIA (PK) | — |
| CODBENEFICIOFISCAL | VARCHAR2(4000) | Código do beneficio fiscal | OPERACIONAL | — |
| CALCICMSDESON | VARCHAR2(1) | Calcula ICMS desoneração | OPERACIONAL | — |
| PERCDESONERACAO | NUMBER(8,4) | Percentual de desoneração | OPERACIONAL | — |
| CODMOTIVODESONERACAO | NUMBER(4,0) | Código Motivo desoneração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Numero da regiao | CHAVE PRIMÁRIA (PK) | — |
| CFOP | NUMBER(8,0) | Código fiscal | OPERACIONAL | — |
| CFOPEXTERNO | NUMBER(8,0) | Código Fiscal externo | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(12,4) | Aliquota de icms | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(12,4) | Aliquota ICMS | OPERACIONAL | — |
| CODICMTAB | NUMBER(12,4) | Codigo ICMS | OPERACIONAL | — |
| PERCALIQFCPICMS | NUMBER(18,6) | Aliquota do fundo de combate a pobreza. | OPERACIONAL | — |
| PERDESCICMISENCAO | NUMBER(8,4) | Percentual desconto ICMS iserncao | OPERACIONAL | — |
| CODOBSERVACAOC5 | NUMBER(6,0) | Vinculo entre a tributação e as tabelas de integraçao da Consinco | OPERACIONAL | — |
| TIPOTRIBUTACAO | VARCHAR2(2) | Tipo da tributação - U : por UF; R : por Região | OPERACIONAL | — |
| SITTRIBUTSN | VARCHAR2(3) | CST de Simples Nacional, recebe o campo SITTRIBUTSIMPLESNAC | OPERACIONAL | — |
| DTINCLUSAO | TIMESTAMP(6) | Data de inclusão do registro na tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
