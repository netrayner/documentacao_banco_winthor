# 📊 Tabela: PCLANCNF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Transação da nota de entrada | OPERACIONAL | — |
| RECNUM | NUMBER(10,0) | Recnum referente ao item na pclanc | OPERACIONAL | — |
| DTVENC | DATE | Data devencimento | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Valor da parcela | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| DUPLIC | VARCHAR2(2) | Número da duplicata | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança do Sefaz | OPERACIONAL | — |
| CNPJCREDENCCARTAO | VARCHAR2(18) | CNPJ de credenciadora do cartão | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | Número de autorização do cartão | OPERACIONAL | — |
| BANDEIRACARTAO | VARCHAR2(3) | Bandeira do cartão | OPERACIONAL | — |
| TP_INTEGRA | VARCHAR2(2) | Tipo de Integração para pagamento (1=TEF/2=POS) | OPERACIONAL | — |
| INDPAG | NUMBER(1,0) | Indicador da Forma de Pagamento(0=A vista/1=A prazo) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
