# 📊 Tabela: PCAJUSTEPERSONALIZADOC197

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(9,0) | Identificador do registro | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Define a operação | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(2) | Define do tipo da operação | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | Define o tipo da pessoa, Física ou Jurídica | OPERACIONAL | — |
| DTVIGENCIAINICIO | DATE | Data de Inicio da legislação | OPERACIONAL | — |
| DTVIGENCIAFIM | DATE | Data de fim da legislação | OPERACIONAL | — |
| CODIGOOBS | VARCHAR2(6) | Código da observação | OPERACIONAL | — |
| DESCRICAOOBS | VARCHAR2(80) | Descrição da observação | OPERACIONAL | — |
| CODIGOAJUSTE | VARCHAR2(10) | Código do ajuste | OPERACIONAL | — |
| FINALIDADEAJUSTE | VARCHAR2(80) | Finalidade do ajuste | OPERACIONAL | — |
| TIPOBASECALCICMS | VARCHAR2(2) | Tipo de base de cálculo será usada | OPERACIONAL | — |
| TIPOALIQUOTAICMS | VARCHAR2(2) | Tipo de alíquota será usada no cálculo | OPERACIONAL | — |
| VLALIQUOTAICMS | NUMBER(18,4) | Valor da aliquota específica | OPERACIONAL | — |
| GERAVALORICMSOUTROS | VARCHAR2(1) | Define se irá gerar em ICMS ou OUTROS | OPERACIONAL | — |
| SQL | CLOB | SQL gerado conforme marcações | OPERACIONAL | — |
| GERABASECALCULONULL | VARCHAR2(1) | Determina gerar a base nula ou não | OPERACIONAL | — |
| GERAALIQUOTAICMSNULL | VARCHAR2(1) | Determina gerar a aliquota de icms nula ou não | OPERACIONAL | — |
| DEVFORNEC | VARCHAR2(1) | DEFINE SE A SAIDA É UMA DEVOLUÇÃO DE FORNECEDOR | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
