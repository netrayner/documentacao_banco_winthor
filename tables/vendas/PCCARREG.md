# 📊 Tabela: PCCARREG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCAR | NUMBER(8,0) | Número do carregamento | CHAVE PRIMÁRIA (PK) | — |
| DTSAIDA | DATE | Data de saída | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| CODVEICULO | NUMBER(4,0) | Indica o código do veículo do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | [PCVEICUL](../core/PCVEICUL.md) (lógica) |
| TOTPESO | NUMBER(10,2) | Total de peso | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Descricao coluna TOTVOLUME | OPERACIONAL | — |
| VLTOTAL | NUMBER(14,2) | Valor total do pedido | OPERACIONAL | — |
| DTFECHA | DATE | Data de fechamento da carga. | OPERACIONAL | — |
| DESTINO | VARCHAR2(20) | Destino principal | OPERACIONAL | — |
| NUMNOTAS | NUMBER(10,0) | Número de notas fiscais da pré-carga | OPERACIONAL | — |
| CODCAIXA | NUMBER(8,0) | Código da Caixa. | OPERACIONAL | — |
| PERCOM | NUMBER(6,2) | Percentual de comissão | OPERACIONAL | — |
| NUMENT | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMCID | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PREVCHEG | DATE | Sem descrição | OPERACIONAL | — |
| DTRETORNO | DATE | Data de retorno | OPERACIONAL | — |
| CODCONF | NUMBER(8,0) | Código do usuário que realizou a conferência | OPERACIONAL | — |
| DT_CANCEL | DATE | DATA DE CANCELAMENTO DE REQUISIÇÃO | OPERACIONAL | — |
| DATAMON | DATE | Data de montagem da pré-carga | OPERACIONAL | — |
| CODFUNCMON | NUMBER(8,0) | Código do montador da pré-carga | OPERACIONAL | — |
| DATAMAPA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCMAPA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMVIASMAPA | NUMBER(2,0) | Numero de vias da emissao mapa | OPERACIONAL | — |
| DTCAIXA | DATE | Sem descrição | OPERACIONAL | — |
| DTFAT | DATE | Data de faturamento | OPERACIONAL | — |
| CODFUNCFAT | NUMBER(8,0) | Matrícula do Funcionário responsável pelo Faturamento do Pedido de Beneficiamento. | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Usuário cancelamento | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DATACONF | DATE | DATA DA CONFERENCIA | OPERACIONAL | — |
| QTITENS | NUMBER(6,0) | Quantidade de itens da nota fiscal. \|Campo do tipo numérico, de tamanho 9. | OPERACIONAL | — |
| OBSFATUR | VARCHAR2(255) | Sem descrição | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | TIPOCARGA | OPERACIONAL | — |
| KMINICIAL | NUMBER(12,2) | Kilometragem inicial | OPERACIONAL | — |
| KMFINAL | NUMBER(12,2) | Kilometragem final | OPERACIONAL | — |
| DTSAIDAVEICULO | DATE | Data de saída do veículo | OPERACIONAL | — |
| CODROTAPRINC | NUMBER(4,0) | Código da rota principal | OPERACIONAL | — |
| NUMDIARIAS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCAJUD | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PAGCOMMOTMIN | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLVALERETENCAO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| HORAFECHA | NUMBER(2,0) | Hora do fechamento | OPERACIONAL | — |
| MINUTOFECHA | NUMBER(2,0) | Minuto do fechamento | OPERACIONAL | — |
| NUMCAROL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CONHECFRETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCAROPERLOG | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTFECHACOMISSMOT | DATE | Sem descrição | OPERACIONAL | — |
| QTCOMBUSTIVEL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| BALCAOBAIXADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBSDESTINO | VARCHAR2(80) | Observação do destino | OPERACIONAL | — |
| VLFRETE | NUMBER(16,2) | Valor do frete | OPERACIONAL | — |
| ABASTECIDO | VARCHAR2(1) | ABASTECIDO | OPERACIONAL | — |
| MAPAGERADOWMS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONHECGERADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MAPAGERADOWMSPAL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HORAMON | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOMON | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| QTCAIXAS | NUMBER(4,0) | Quantidade de caixas que vieram no caminhão | OPERACIONAL | — |
| NUMCARWMS | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLCOMBUSTIVEL | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| DTINICIOCHECKOUT | DATE | Data início checkout. | OPERACIONAL | — |
| DTFIMCHECKOUT | DATE | Data fim checkout. | OPERACIONAL | — |
| DATAHORAMAPA | DATE | Sem descrição | OPERACIONAL | — |
| CARGASECUNDARIA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMLANCDIARIA | NUMBER(10,0) | Número do Lançamento gerado pela 1449 na geração de Diárias de Viagens e Despesas Ajudante para não permitir o lançamento novamente. | OPERACIONAL | — |
| NUMCARBROKER | NUMBER(8,0) | Número de um carregamento Broker que será impresso junto com o mapa de separação de um carregamento normal. | OPERACIONAL | — |
| PERCOMTERC | NUMBER(6,2) | Percentual de comissão, por faixa, aplicado no cálculo da comissão para o motorista freteiro. | OPERACIONAL | — |
| PERCOMAJUD | NUMBER(6,2) | Percentual de comissão, por faixa, aplicado no cálculo da comissão para o ajudante. | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(2) | Identifica se as faixas informadas foram por Valor do Carregamento ou Peso do Carregamento ("P" ou "V"). | OPERACIONAL | — |
| VLDIARIA | NUMBER(18,6) | Valor da diária | OPERACIONAL | — |
| VLDESPAJUDANTE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| LACRE | VARCHAR2(40) | Descrição do Lacre. Usado no WMS, na integração WinThor X ALCIS. | OPERACIONAL | — |
| GEOVOLUMETOTAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| FROTA_PESO | NUMBER(5,0) | Dados de Frota: quantidade de peso do frete. | OPERACIONAL | — |
| DATACONFFIM | DATE | Indica a data de fim de conferência do carregamento. | OPERACIONAL | — |
| DTINICIALPEND | DATE | Indica a data de inicio da pendência do carregamento. | OPERACIONAL | — |
| DTFINALPEND | DATE | Indica a data de fim da pendência do carregamento. | OPERACIONAL | — |
| SEGURADA | VARCHAR2(1) | Indica se o carregamento e segurado. | OPERACIONAL | — |
| CODFILIALSAIDA | VARCHAR2(2) | Indica o código da filial de saída do veículo . | OPERACIONAL | — |
| CODFUNCMAPACARAGRUPADO | NUMBER(8,0) | Indica o código funcionario do mapa de separação dos carregamentos agrupados. | OPERACIONAL | — |
| DATAHORAMAPACARAGRUPADO | DATE | Indica o emissão do mapa de separação dos carregamentos agrupados. | OPERACIONAL | — |
| NUMCARAGRUPADO | NUMBER(8,0) | Indica o número do carregamento agrupado. | OPERACIONAL | — |
| NUMVIASCARAGRUPADO | NUMBER(2,0) | Indica o número de vias do carregamento agrupado. | OPERACIONAL | — |
| CODMOTORISTACARAGRUPADO | NUMBER(8,0) | Indica o código motorista do carregamento agrupado. | OPERACIONAL | — |
| CODVEICULCARAGRUPADO | NUMBER(4,0) | Indica o código veículo do carregamento agrupado. | OPERACIONAL | — |
| DATACARAGRUPADO | DATE | Indica a data do carregamento agrupado. | OPERACIONAL | — |
| TRANSFERENCIA | VARCHAR2(1) | Indica carga com transferência. | OPERACIONAL | — |
| LANCTOCPAGARFECHCOMISS414 | VARCHAR2(1) | Indica lançamento de Contas a Pagar no Fech. Comissão na 414. | OPERACIONAL | — |
| DTFECHACOMMOTTRANSB | DATE | Indica a data de fechamento comissão motorista. | OPERACIONAL | — |
| DTFECHACOMAJUDTRANSB | DATE | Indica a data de fechamento comissão ajudante. | OPERACIONAL | — |
| DTFECHACOMAJUD | DATE | Indica a data de fechamento comissão ajudante. | OPERACIONAL | — |
| CODMOTTRANSBORDO | NUMBER(8,0) | Indica o código do motorista transbordo. | OPERACIONAL | — |
| CODAJUDTRANSBORDO | NUMBER(8,0) | Indica o código do motorista ajudante. | OPERACIONAL | — |
| OBSDESTINOAGRUP | VARCHAR2(200) | Observações destino das cargas agrupadas. | OPERACIONAL | — |
| DESTINOAGRUP | VARCHAR2(100) | Destino das cargas agrupadas. | OPERACIONAL | — |
| OBSACERTO | VARCHAR2(500) | Observações sobre o acerto do carregamento, na rotina 402. | OPERACIONAL | — |
| PERCFRETERETIDO | NUMBER(8,4) | Percentual de frete retido. | OPERACIONAL | — |
| VLFIXO | NUMBER(12,2) | Vl. fixo de entrega. | OPERACIONAL | — |
| VLPED | NUMBER(12,2) | Vl. de entrega por pedido. | OPERACIONAL | — |
| PERGRIS | NUMBER(8,4) | Percentual Gris do carregamento. | OPERACIONAL | — |
| VALORKG | NUMBER(18,6) | Valor do frete do carregamento por kg. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Cód. Do conferente. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| LANCARDESPDESCFINAUTOMATIC | VARCHAR2(1) | Lança desconto automático. | OPERACIONAL | — |
| CODFUNCSAIDACAR | NUMBER(8,0) | Cód. Func. Que deu saida na carga. | OPERACIONAL | — |
| CODFUNCRETORNOCAR | NUMBER(8,0) | Cód. Func. Que deu retorno da carga | OPERACIONAL | — |
| SEGUNDOMON | NUMBER(2,0) | Segundo em que a montagem da carga foi realizada | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de exportação dos dados enviados à integradora WMW. | OPERACIONAL | — |
| OBSEXPORTACAO | VARCHAR2(20) | Observação vindo do retorno da integradora WMW. | OPERACIONAL | — |
| CODFUNCAJUD2 | NUMBER(8,0) | Segundo ajudante | OPERACIONAL | — |
| CODFUNCAJUD3 | NUMBER(8,0) | Terceiro ajudante | OPERACIONAL | — |
| CODVEICULO1 | NUMBER(4,0) | Veículo 1 | OPERACIONAL | — |
| CODVEICULO2 | NUMBER(4,0) | Veículo 2 | OPERACIONAL | — |
| NUMONUCARGA | VARCHAR2(4) | Número ONU / U N | OPERACIONAL | — |
| NOMEAPROPRIADOCARGA | VARCHAR2(150) | Nome apropriado para transporte | OPERACIONAL | — |
| DIVISAOCARGA | VARCHAR2(40) | Classe ou Subclasse/divisão | OPERACIONAL | — |
| GRUPOEMBCARGA | VARCHAR2(6) | Grupo de Embalagem | OPERACIONAL | — |
| QTDTOTALPRODCARGA | VARCHAR2(60) | Quantidade Total por produto | OPERACIONAL | — |
| PONTOFUGORCARGA | VARCHAR2(6) | Ponto de Fugor | OPERACIONAL | — |
| SEGUNDOSFECHA | NUMBER(2,0) | Segundos do encerramento do carregamento | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| CODTIPOVEICULO | NUMBER(3,0) | Código do tipo do veículo | CHAVE ESTRANGEIRA (FK) | [PCTIPOVEICULO](../outros/PCTIPOVEICULO.md) |
| CODPERFILVEICULO | NUMBER(3,0) | Código do perfil do veículo | CHAVE ESTRANGEIRA (FK) | [PCPERFILVEICULO](../outros/PCPERFILVEICULO.md) |
| TIPOCALCULOCOMISSAOFRETISTA | VARCHAR2(1) | Tipo Calc. Comissão Fret. | OPERACIONAL | — |
| CODFUNTIPOCALCCOMISSAOFRETISTA | NUMBER(8,0) | Cod. Fun. Tipo. Calc. Comissão Fret. | OPERACIONAL | — |
| LIBERA_RETAGUARDA | VARCHAR2(1) | Parametro para liberar ou não retaguarda | OPERACIONAL | — |
| CODFUNCLIBEROURET | NUMBER(8,0) | Funcionario que liberou a retaguarda | OPERACIONAL | — |
| DATALIBEROURET | DATE | Data que liberou retaguarda | OPERACIONAL | — |
| NUMCARMANIFCONCLUIDOFV | VARCHAR2(1) | Carregamento TV 13 concluido força de vendas | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Código do funcionário do fechamento | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| OBSFRETE | VARCHAR2(4000) | Observação de frete veículo | OPERACIONAL | — |
| LANCIMPPRIMPARC | VARCHAR2(1) | LANÇAR IMPOSTOS EM X PRIMEIRAS PARCELAS NO FATURAMENTO | OPERACIONAL | — |
| NUMONDA | NUMBER(18,6) | Indica o número da onda | OPERACIONAL | — |
| ORDEMSEP | NUMBER(4,0) | Ordem de separação do carregamento | OPERACIONAL | — |
| ORDEMCONF | NUMBER(4,0) | Ordem de conferência do carregamento | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código da viagem na SofitView | OPERACIONAL | — |
| ULTIMASITUACAOCFAT | VARCHAR2(100) | Última Situação da Central de Faturamento | OPERACIONAL | — |
| DATAULTIMASITUACAOCFAT | DATE | Data Situação da Central de Faturamento | OPERACIONAL | — |
| PRIORIDADE | NUMBER(3,0) | Prioridade de execução - Vocollect | OPERACIONAL | — |
| CODBOX | NUMBER(4,0) | Número do Box conforme finalização da separação no WMS | OPERACIONAL | — |
| MAPAPORCARREG | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTULTALTER | DATE | Data e hora de alteração do registro | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Data e hora da última alteração da sofit | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| IDEXTERNOCOLETAENTREGA | VARCHAR2(40) | Index de integração | OPERACIONAL | — |
| SITUACAOCOLETAENTREGA | VARCHAR2(40) | SITUACAO COLETA ENTREGA | OPERACIONAL | — |
| DTENTGACOLETAENTREGA | DATE | Data Entrada GA Coleta Entrega | OPERACIONAL | — |
| DTULTALTOCOLETAENTREGA | DATE | Data Ultima Alto Coleta Eentrega | OPERACIONAL | — |
| TIPOEXPEDICAOCESTABASICA | VARCHAR2(2) | Indica o tipo de expedição utilizado no início do fluxo que deve ser utilizado até o fim | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Define qual a cobrança foi utilizada no faturamento da carga | OPERACIONAL | [PCCOB](../core/PCCOB.md) (lógica) |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Carregamentos válidos:** filtre `C.NUMCAR > 0 AND C.CODMOTORISTA > 0 AND C.KMINICIAL > 0 AND C.DT_CANCEL IS NULL`.
- **Relacionamentos principais:**
  - Motorista e ajudante: `CODMOTORISTA` e `CODFUNCAJUD` referenciam `PCEMPR.MATRICULA`.
  - Itens da carga: `PCPEDI.NUMCAR = C.NUMCAR` (join com `PCPRODUT` para peso/volume).
  - Pedidos e notas da carga: `PCPEDC.NUMCAR = C.NUMCAR` e `PCNFSAID.NUMCAR = C.NUMCAR`.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
