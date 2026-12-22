# 📊 Tabela: PCSUPPLIPARAMFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CONDFINANC | VARCHAR2(9) | Condição de Financiamento | OPERACIONAL | — |
| DTFATURAMENTO | DATE | Data do Faturamento | OPERACIONAL | — |
| DTVENC1 | DATE | Data do 1º Vencimento | OPERACIONAL | — |
| PLANO | NUMBER(2,0) | Quantidade de parcelas | OPERACIONAL | — |
| COEFICIENTE | NUMBER(18,6) | Coeficiente suppliercard - Parametrização de faturamento | OPERACIONAL | — |
| TAXA | NUMBER(13,4) | Taxa suppliercard - Parametrização de faturamento | OPERACIONAL | — |
| QTDDIASPGTOPARCEIRO | NUMBER(2,0) | Quantidade de dias para o pagamento do parceiro suppliercard - Parametrização de faturamento | OPERACIONAL | — |
| FILIAL | VARCHAR2(4) | Código da filial na suppliercard | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | 0=Física,  1=Jurídica, NULL=Ambos | OPERACIONAL | — |
| TIPOCLIENTE | VARCHAR2(5) | Código do tipo de cliente cadastrado na suppliercard | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(2) | 0=Padrão, 1=Pague Flex | OPERACIONAL | — |
| QTDIASVENCPARCELA1 | NUMBER(5,0) | Qtde de dias para o primeiro vencimento. | OPERACIONAL | — |
| VLRTXANTECIPACAO | NUMBER(18,6) | Taxa de Antecipação | OPERACIONAL | — |
| CODEMSUPPLI | VARCHAR2(2) | Código da empresa parceira informado pela Suppliercard | OPERACIONAL | — |
| VLRTXCANCELAMENTO | NUMBER(18,6) | Taxa de Cancelamento | OPERACIONAL | — |
| VLRTXPRORROGACAO | NUMBER(18,6) | Taxa de Prorrogação | OPERACIONAL | — |
| TIPOCONDICAO | NUMBER(1,0) | Tipo de Condição: 1=Padrão, 0=Flex | OPERACIONAL | — |
| QTDDIASPROXVENC | NUMBER(5,0) | Qtde de dias para cálculo dos próximos vencimentos | OPERACIONAL | — |
| ID | NUMBER(8,0) | Chave da tabela | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
