# 📊 Tabela: PCCONTRATOEMPRESTIMO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQCONTRATOEMPRESTIMO | NUMBER(10,0) | Número sequencial do contrato | OPERACIONAL | — |
| NUMCONTRATO | VARCHAR2(20) | Número do contrato de empréstimo FINIMP | OPERACIONAL | — |
| DTCONTRATO | DATE | Data do contrato de empréstimo FINIMP | OPERACIONAL | — |
| TIPOCONTRATO | VARCHAR2(1) | Tipo do contrato | OPERACIONAL | — |
| MOEDAESTRANGEIRA | NUMBER(6,0) | Código da moeda estrangeira de negociação | OPERACIONAL | — |
| DTCOTACAO | DATE | Data da cotação da moeda estrangeira de negociação | OPERACIONAL | — |
| PRAZOPER | NUMBER(4,0) | Prazo da operação do empréstimo FINIMP | OPERACIONAL | — |
| TXJURO | NUMBER(12,2) | Taxa de juros | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código parceiro(banco) | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do caixa/banco (não utilizado no empréstimo FINIMP) | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observações definidas pelo usuário | OPERACIONAL | — |
| VLRTOTAL | NUMBER(12,2) | Valor total do empréstimo em reais | OPERACIONAL | — |
| TIPOEMPRESTIMO | VARCHAR2(1) | Tipo do emprestimo | OPERACIONAL | — |
| MOEDANACIONAL | VARCHAR2(1) | Gravar sempre 'S' se o empréstimo foi adquirido em moeda nacional e 'N' se foi adquirido em moeda estrangeira | OPERACIONAL | — |
| VALORPRINCIPAL | NUMBER(14,2) | Valor principal do contrato. | OPERACIONAL | — |
| JUROSMOEDAESTRANGEIRA | VARCHAR2(1) | Informar se utiliza juros de moeda estrangeira no contrato | OPERACIONAL | — |
| VLRJUROS | NUMBER(12,2) | Valor dos juros, relacionado ao campo JUROSMOEDAESTRANGEIRA | OPERACIONAL | — |
| CONTROLASALDOFORNEC | VARCHAR2(1) | Controlar saldo por fornecedor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
