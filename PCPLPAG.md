# 📊 Tabela: PCPLPAG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLPAG | NUMBER(4,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Indica a descrição. | OPERACIONAL | — |
| NUMDIAS | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| TIPOPRAZO | VARCHAR2(1) | Tipo de prazo | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Número de dias 1 | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Número de dias 2 | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Número de dias 3 | OPERACIONAL | — |
| DTVENC1 | DATE | Data fixa 1 | OPERACIONAL | — |
| DTVENC2 | DATE | Data fixa 2 | OPERACIONAL | — |
| DTVENC3 | DATE | Data fixa 3 | OPERACIONAL | — |
| NUMPR | NUMBER(6,2) | Coluna tabela de preço | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Tipo de venda | OPERACIONAL | — |
| PERTXFIM | NUMBER(8,4) | % acréscimo ou desconto | OPERACIONAL | — |
| OBS | VARCHAR2(2) | Observação | OPERACIONAL | — |
| OFERTA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Número de dias 4 | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Número de dias 5 | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Número de dias 6 | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Número de dias 7 | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Número de dias 8 | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Número de dias 9 | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Número de dias 10 | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Número de dias 11 | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Número de dias 12 | OPERACIONAL | — |
| VENDABK | VARCHAR2(1) | Aceita venda BK | OPERACIONAL | — |
| VLMINPEDIDO | NUMBER(12,2) | Valor mínimo para pedido | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Cobrança para planos com mais de 3 parcelas | OPERACIONAL | — |
| TIPOENTRADA | NUMBER(1,0) | Tipo de entrada | OPERACIONAL | — |
| LETRAPLPAG | VARCHAR2(2) | Letra | OPERACIONAL | — |
| MARGEMMIN | NUMBER(5,2) | Margem mínima | OPERACIONAL | — |
| NUMITENSMINIMO | NUMBER(4,0) | Quantidade minima de itens por pedido | OPERACIONAL | — |
| OBSPLPAG | VARCHAR2(100) | Observação plano pagamento | OPERACIONAL | — |
| PERTXFIMPALM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODEQUIPE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| TIPORESTRICAO | VARCHAR2(2) | Tipo de restrição | OPERACIONAL | — |
| CODRESTRICAO | NUMBER(8,0) | Código restrição ¿ Origem Pedido 1 - Telemarketing 2 - Balcão 3 - Balcão Reserva 4 - Força de Vendas | OPERACIONAL | — |
| CODPLPAGKRAFT | VARCHAR2(3) | Condição pagamento (Kraft) | OPERACIONAL | — |
| ENVIAPLANOFV | VARCHAR2(1) | Envia para força de vendas | OPERACIONAL | — |
| PRAZOPONDERADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USAPLPAGAUTOSERVICO | VARCHAR2(1) | Usa plano de pagamento de auto serviço | OPERACIONAL | — |
| USADESCLINHAPROD | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ENTRADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FORMAPARCELAMENTO | VARCHAR2(1) | Tipo parcelamento | OPERACIONAL | — |
| NUMPARCELAS | NUMBER(2,0) | Quantidade de parcelas | OPERACIONAL | — |
| NUMDIASCARENCIA | NUMBER(4,0) | Quantidade de dias de carência | OPERACIONAL | — |
| NUMDIASCARTAO | NUMBER(4,0) | Tipo parcelamento varejo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica qual filial o plano de pagamento poderá ser usado. É opcional, logo, se estiver vazio, pode ser utilizado em todas as filiais. | OPERACIONAL | — |
| USAPRAZOADICIONALPCCLIENT | VARCHAR2(1) | Indica se usa prazo adicional do cadastro do cliente. | OPERACIONAL | — |
| DESCRICAO2 | VARCHAR2(45) | Indica a descrição. | OPERACIONAL | — |
| VLTXCARNE | NUMBER(8,2) | Indica o valor taxa carne. | OPERACIONAL | — |
| TXFATOR | NUMBER(18,6) | Indica o fator da taxa. | OPERACIONAL | — |
| USADESCFINANCEIRO | VARCHAR2(1) | Indica se utiliza desconto financeiro. | OPERACIONAL | — |
| USAMULTIFILIAL | VARCHAR2(1) | Usa multi filial. | OPERACIONAL | — |
| NUMEROPARCELASDIAFIXO | NUMBER(2,0) | Qtde de parcelas para o plano dia fixo | OPERACIONAL | — |
| DIASCARENCIA | NUMBER(2,0) | Dias de carência | OPERACIONAL | — |
| DIAFIXO | NUMBER(2,0) | Dia fixo para parcelamento | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do plano de pagamento. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Grava o código do funcionário | OPERACIONAL | — |
| NUMDIASATRASOINI | NUMBER(4,0) | Intervalo Inicial de numero de dias de atraso médio para alteração do plano de pagamento do cliente de forma automática. | OPERACIONAL | — |
| NUMDIASATRASOFIM | NUMBER(4,0) | Intervalo final de numero de dias de atraso médio para alteração do plano de pagamento do cliente de forma automática. | OPERACIONAL | — |
| DESCENTLIMCREDCLI | VARCHAR2(1) | Não Descontar a Entrada no Limite de Credito do Cliente | OPERACIONAL | — |
| VLMINPARCELA | NUMBER(18,6) | Valor Minimo das parcelas do pedido | OPERACIONAL | — |
| DIASMINPARCELA | NUMBER(6,0) | Dias minimos entre as parcelas variáveis | OPERACIONAL | — |
| DIASMAXPARCELA | NUMBER(6,0) | Dias máximos entre as parcelas variáveis | OPERACIONAL | — |
| NAOCOBRARTXBOLETO | VARCHAR2(1) | Não cobrar TX de Boleto, para cobranças do tipo Boleto | OPERACIONAL | — |
| USASUPPLICARD | VARCHAR2(1) | Usa plano de pgamemento Suppliecard | OPERACIONAL | — |
| CONDFINANC | VARCHAR2(9) | Condição de Financiamento | OPERACIONAL | — |
| CODSUPPLICARD | VARCHAR2(15) | Condição de Financiamento supplicard | OPERACIONAL | — |
| DIAFIXOCLIPRIMPARC | VARCHAR2(1) | Dia Fixo Cliente Apenas Primeira Parcela | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| TIPOPLANO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTULTALTER | DATE | Data de ultima alteração | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro do registro | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteracao | OPERACIONAL | — |
| NAODESCENTLIMCREDCLI | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
