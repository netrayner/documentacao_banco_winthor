# 📊 Tabela: PCFECHAMENTOMAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de Venda | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Pretação de Venda | OPERACIONAL | — |
| DUPLIC | NUMBER(10,0) | Duplicata / NF | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do Carregamento | OPERACIONAL | — |
| NUMCHECKOUT | NUMBER(8,0) | Número do Checkout | OPERACIONAL | — |
| CODFUNCCHECKOUT | NUMBER(8,0) | Código do Funcionário Checktout | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor Pretação | OPERACIONAL | — |
| DTVENC | DATE | Data de Vencimento | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de Cobrança | OPERACIONAL | — |
| VPAGO | NUMBER(10,2) | Valor Pago | OPERACIONAL | — |
| TXPERM | NUMBER(10,2) | Valor Juros | OPERACIONAL | — |
| DTPAG | DATE | Data de Pagamento | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de Emissão | OPERACIONAL | — |
| PERDESC | NUMBER(6,2) | Percentual de Desconto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| DTVENCORIG | DATE | Data de Venc Original | OPERACIONAL | — |
| CODCOBORIG | VARCHAR2(4) | Cod. Cobrança Original | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | NSU TEF | OPERACIONAL | — |
| PRESTTEF | NUMBER(2,0) | Prest TEF | OPERACIONAL | — |
| QTPARCELASPOS | NUMBER(3,0) | Quantidade Parcelas POS | OPERACIONAL | — |
| OBSERVACAOMAP | VARCHAR2(4000) | Observação Mapeamento | OPERACIONAL | — |
| DATA | DATE | Data Mapeamento | OPERACIONAL | — |
| GERAPARCELAMENTOTEF | VARCHAR2(1) | Gerar Parcelamento TEF | OPERACIONAL | — |
| INFORMADADOSBXCCRED | VARCHAR2(1) | Informa dados de Cartão | OPERACIONAL | — |
| DESDCARTAOFECHCARGA | VARCHAR2(1) | Desdobra Cartão no Fechamento | OPERACIONAL | — |
| USOUPARCELAMENTOAUTOMATICO | VARCHAR2(1) | Usou Desdobramento Automático | OPERACIONAL | — |
| USOUPARCELAMENTOMANUAL | VARCHAR2(1) | Usou Desdobramento Manual | OPERACIONAL | — |
| TITCOMNUMCARCAIXA | VARCHAR2(1) | Exibe Carregamento no Caixa | OPERACIONAL | — |
| PERMITEVENDAECF402 | VARCHAR2(1) | Exibe Caixa no Carregamento | OPERACIONAL | — |
| NUMSEQ | NUMBER(18,0) | Número Sequencial | OPERACIONAL | — |
| TIPOFECHAMENTO | VARCHAR2(100) | Carregamento / Caixa / Carregamento Zero | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
