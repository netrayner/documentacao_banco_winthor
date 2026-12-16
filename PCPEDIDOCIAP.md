# 📊 Tabela: PCPEDIDOCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do Pedido | CHAVE PRIMÁRIA (PK) | — |
| DTEMISSAO | DATE | Data emissão | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor total do pedido | OPERACIONAL | — |
| VLENTREGUE | NUMBER(12,2) | Valor entregue do pedido | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Tipo do pedido | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do Comprador | OPERACIONAL | — |
| CODPARCELA | NUMBER(6,0) | Código parcelamento contas a pagar previsto | OPERACIONAL | — |
| DTPREVENT | DATE | Data previsão de entrega | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observação 1 | OPERACIONAL | — |
| OBS2 | VARCHAR2(100) | Observação 2 | OPERACIONAL | — |
| OBS3 | VARCHAR2(100) | Observação 3 | OPERACIONAL | — |
| OBS4 | VARCHAR2(100) | Observação 4 | OPERACIONAL | — |
| OBS5 | VARCHAR2(100) | Observação 5 | OPERACIONAL | — |
| OBS6 | VARCHAR2(100) | Observação 6 | OPERACIONAL | — |
| OBS7 | VARCHAR2(100) | Observação 7 | OPERACIONAL | — |
| TIPOFRETEFOB | VARCHAR2(3) | Tipo de frete | OPERACIONAL | — |
| CODFUNCLIBERA | NUMBER(8,0) | Código usuário liberação do pedido | OPERACIONAL | — |
| DTLIBERA | DATE | Data liberação do pedido | OPERACIONAL | — |
| CODROTINALANC | NUMBER(4,0) | Rotina inclusão do pedido | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Código usuário inclusão do pedido | OPERACIONAL | — |
| CODFUNCALTERACAO | NUMBER(8,0) | Código usuário alteração do pedido | OPERACIONAL | — |
| CALCIPICOMDESC | VARCHAR2(1) | Calcular IPI com desconto comercial | OPERACIONAL | — |
| CALCIPICOMFRETENF | VARCHAR2(1) | Calcular IPI com Frete CIF | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDICM | VARCHAR2(1) | Deduzir SUFRAMA da base de calculo do Crédido Presumido | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDPIS | VARCHAR2(1) | Deduzir SUFRAMA da base de calculo do PIS/COFINS. | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCICMS | VARCHAR2(1) | Utiliza Outras Despesas/Seguro base de calculo do ICMS. | OPERACIONAL | — |
| CALCSUFRAMASOBREPLIQUIDO | VARCHAR2(1) | Considera Desconto Comercial base de calculo do SUFRAMA. | OPERACIONAL | — |
| DEDUZIRSUFRAMABCSTALIQ1 | VARCHAR2(1) | Considera SUFRAMA da base de calculo do ST. | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Considera IPI da base de calculo do PIS/COFINS. | OPERACIONAL | — |
| CONSSTNFPISCOFINS | VARCHAR2(1) | Considera ST NF da base de calculo do PIS/COFINS. | OPERACIONAL | — |
| USAPERCICMSNAALIQEXTST | VARCHAR2(1) | Utiliza alíquota de ICMS da NF do calculo do ST alíquota externa. | OPERACIONAL | — |
| ISENTOST | VARCHAR2(1) | Isento de ST | OPERACIONAL | — |
| CALCULARIPIPESOLIQ | VARCHAR2(1) | Calcular IPI por Quilo utilizando o pelo Líquido. | OPERACIONAL | — |
| CONSIPICALCBASECREPRES | VARCHAR2(1) | Considera IPI da base de calculo do Crédito Presumido. | OPERACIONAL | — |
| CONSIPICALCBASEST | VARCHAR2(1) | Considera IPI da base de calculo do ST. | OPERACIONAL | — |
| UTILIZADESCCALCICMS | VARCHAR2(1) | Utiliza Desconto Comercial base de cálculo do ICMS. | OPERACIONAL | — |
| UTILIZADESCCALCST | VARCHAR2(1) | Utiliza Desconto Comercial base de cálculo do ST. | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCIPI | VARCHAR2(1) | Utiliza Outras Despesas/Seguro base de calculo do IPI. | OPERACIONAL | — |
| UTILIZAFRETECALCICMS | VARCHAR2(1) | Utiliza Frete CIF na base de calculo do ICMS | OPERACIONAL | — |
| UTILIZAOUTDESPCALCSUFRAMA | VARCHAR2(1) | Utiliza Outras Despesas/Seguro base de calculo do SUFRAMA | OPERACIONAL | — |
| DEDFRETECIFCREDPRESICMS | VARCHAR2(1) | Utiliza Frete CIF na base de calculo do ICMS Presumido | OPERACIONAL | — |
| CONSMAIORICMSVLPAUTA | VARCHAR2(1) | Considera maior valor entre o %IVA e Valor de Pauta p/ calculo da Base ICMS. | OPERACIONAL | — |
| USAOUTRASDESPSEGUROPISCOFINS | VARCHAR2(1) | Utiliza Outras Despesas/Seguro base de calculo do PIS/COFINS | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI na base de calculo do ICMS | OPERACIONAL | — |
| USADRAWBACK | VARCHAR2(1) | Usa Drawback | OPERACIONAL | — |
| DTCANCEL | DATE | Data do Cancelamento do Pedido | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do usuário cancelou o pedido | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Número da negociação | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Código do fornecedor Transporte | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta | OPERACIONAL | — |
| DTCOMPETENCIA | DATE | Data da competência | OPERACIONAL | — |
| TIPOFRETECIFFOB | VARCHAR2(1) | Modalidade de Frete que Transportou a Nota | OPERACIONAL | — |
| CALCDIFALIQUOTAICMS | VARCHAR2(4) | Tipo de calculo de diferença de alíquota (Sistemática) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
