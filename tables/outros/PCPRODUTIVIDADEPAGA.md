# 📊 Tabela: PCPRODUTIVIDADEPAGA

> **Descrição (Oracle):** Registro de pagamento de produtividade para o separador.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRODUTIVIDADEPAGA | NUMBER(6,0) | Cód. Da produtividade paga. | CHAVE PRIMÁRIA (PK) | — |
| MES | VARCHAR2(2) | Referencia do mês de produtividade. | OPERACIONAL | — |
| ANO | VARCHAR2(4) | Referencia do ano de produtividade. | OPERACIONAL | — |
| TIPOPRODUTIVIDADE | VARCHAR2(1) | Referencia do itpo de produtividade. | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Cód. Do fornecedor. | OPERACIONAL | — |
| METAINICIAL | NUMBER(20,6) | Valor minimo da meta a ser cumprida. | OPERACIONAL | — |
| METAFINAL | NUMBER(20,6) | O maior valor da meta que se espera a ser cumprida. | OPERACIONAL | — |
| METAAPAGAR | NUMBER(20,6) | Valor a pagar da meta cumprida. | OPERACIONAL | — |
| METAREALIZADA | NUMBER(20,6) | Meta realizada pelo separador. | OPERACIONAL | — |
| VLORIGINAL | NUMBER(20,6) | Valor a ser pago para o separador. | OPERACIONAL | — |
| VLAPAGAR | NUMBER(20,6) | Valor real a ser paga para o separador. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Numero que faz referencia ao contas a pagar gerado. | OPERACIONAL | — |
| CODMETAVALOR | NUMBER(6,0) | Código relacionado à meta escolhida | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
