# 📊 Tabela: PCBENEFICFISCALCREDPRES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código do Benefício Fiscal | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código da figura tributária rotina 514 | OPERACIONAL | — |
| ALIQICMSNF | VARCHAR2(1000) | Alíquota ICMS da NF | OPERACIONAL | — |
| ALIQCREDPRESUMIDO | NUMBER(12,4) | Alíquota Crédito Presumido | OPERACIONAL | — |
| FORMULACREDPRES | VARCHAR2(200) | Código do cadastro de Formula do Crédito Presumido | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(20) | Origem da Mercadoria | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(1000) | Situação Tributária | OPERACIONAL | — |
| CODFISCAL | VARCHAR2(1000) | Código Fiscal de Operações e de Prestações(CFOP) | OPERACIONAL | — |
| TIPOEMPRESA | VARCHAR2(4) | Tipo Empresa | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | Tipo Pessoa | OPERACIONAL | — |
| CONTRIBUINTECONSFINAL | VARCHAR2(1) | Contribuinte Consumidor Final | OPERACIONAL | — |
| NCM | VARCHAR2(1000) | Nomenclatura Comum do Mercosul | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de Cadastro | OPERACIONAL | — |
| CCREDPRESUMIDO | VARCHAR2(10) | Código de Benefício Fiscal de Crédito Presumido na UF aplicado ao item | OPERACIONAL | — |
| DESCONSIDERARNCM | VARCHAR2(1) | Desconsiderar NCM | OPERACIONAL | — |
| DESCONSIDERARCFOP | VARCHAR2(1) | Desconsiderar CFOP | OPERACIONAL | — |
| IDPRES | NUMBER(10,0) | ID Crédito Presumido | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição da Figura do Crédito Presumido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
