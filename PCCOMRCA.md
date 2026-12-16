# 📊 Tabela: PCCOMRCA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATAINICIO | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATAFIM | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTNF | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VLVENDA | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| VLCOMISSAO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLDEVOLUCAO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLESTORNODEVOL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVALE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVALOR | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERPAGCOM | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| DTFECHA | DATE | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANS | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PERCOMPAG | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCALT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PERCOMORIG | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| VLCOMISORIG | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Indica o código da rotina que a comissão foi gerada. | OPERACIONAL | — |
| TIPOPERIODO | VARCHAR2(20) | Indica o tipo de período informado na 1266: Faturamento ou Fechamento. | OPERACIONAL | — |
| TIPOPREPCOMISSAO | VARCHAR2(1) | Tipo de comissao L - liquidez   F - faturamento | OPERACIONAL | — |
| VALORINSS | NUMBER(12,2) | Valor do imposto INSS sobre a comissão. | OPERACIONAL | — |
| VALORIRRF | NUMBER(12,2) | Valor do imposto de renda sobre a comissão. | OPERACIONAL | — |
| VALORTOTIMPOSTOS | NUMBER(12,2) | Soma dos impostos para o cálculo de comissão de venda. | OPERACIONAL | — |
| VALORISS | NUMBER(12,2) | Valor do imposto ISS sobre a comissão. | OPERACIONAL | — |
| VALORCSRF | NUMBER(12,2) | Valor do CSRF sobre a comissão. | OPERACIONAL | — |
| VALORPIS | NUMBER(12,2) | Valor do PIS sobre a comissão. | OPERACIONAL | — |
| VALORCOFINS | NUMBER(12,2) | Valor do COFINS sobre a comissão. | OPERACIONAL | — |
| VLVALECONSIDERADOBC | NUMBER(12,2) | Valor de vales considerados na base de cálculo do imposto. | OPERACIONAL | — |
| TIPOVALORCOMISSAO | VARCHAR2(3) | Este campo corresponde ao tipo de valor recebido ultilizado no cálculo para gerar a comissão. | OPERACIONAL | — |
| RECNUM_PCCORREN | NUMBER(8,0) | Campo corresponde ao número do vale lançado ao realizar o fechamento da comissão. | OPERACIONAL | — |
| RECNUM_PCLANC | NUMBER(8,0) | Campo corresponde ao número do contas a pagar lançado ao realizar o fechamento da comissão. | OPERACIONAL | — |
| RECNUM_PCCORREN_ADIANT | NUMBER(8,0) | Este campo corresponde ao número do vale lançado. | OPERACIONAL | — |
| COMISSAOEXPORTADA | VARCHAR2(1) | Comissão exportada. | OPERACIONAL | — |
| CONTROLADORM | VARCHAR2(1) | Controlado pelo RM. | OPERACIONAL | — |
| CODCONTAGERENCIAL | NUMBER(10,0) | Código da conta gerencial. | OPERACIONAL | — |
| DTCOMPETENCIAFOLHA | DATE | Data competência folha. | OPERACIONAL | — |
| PERCCOMISSAORATEADA | NUMBER(5,2) | Campo corresponde ao percentual da comissão rateada por RCA/Operador. | OPERACIONAL | — |
| TIPOCOMISSAORATEADA | NUMBER(1,0) | Campo corresponde a qual percentual de rateio foi considerado, o informado na tela ou o cadastrado para o RCA. | OPERACIONAL | — |
| TIPOFUNCCOMISSAORATEADA | VARCHAR2(2) | Campo corresponde a qual tipo de funcionario a comissão corresponde RCA ou Operador. | CHAVE PRIMÁRIA (PK) | — |
| CRITERIOCOMISSAOLIQUIDEZ | VARCHAR2(10) | Critério de apuração da comissão por liquidez | OPERACIONAL | — |
| COMISSAOAGRUPADA | VARCHAR2(1) | Identifica se é para usar comissão agrupada | OPERACIONAL | — |
| CODCOMISSAOAGRUPADA | NUMBER(8,0) | Id da comissão agrupada | OPERACIONAL | — |
| VLFATORCOM | NUMBER(12,2) | Valor do fator de comissão | OPERACIONAL | — |
| CODIGOCOMRCA | NUMBER(14,0) | Campo para identificar os vales que compõe a comissão | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Tipo de comissão (Produto, RCA, Outro) | OPERACIONAL | — |
| NUMSEQ | NUMBER(18,0) | Número Sequencial | OPERACIONAL | — |
| DIASDSR | NUMBER(3,0) | Dias de descanso semanal remunerado | OPERACIONAL | — |
| VALORDSR | NUMBER(12,2) | Valor do descanso semanal remunerado | OPERACIONAL | — |
| DATAINICIOVALES | DATE | DATA DO PERIODO DE VALES | OPERACIONAL | — |
| DATAFIMVALES | DATE | DATA FIM DO PERIODO DE VALES | OPERACIONAL | — |
| DEDUZVLOUTRAS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DEDUZFRETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ABATERVALERCA | VARCHAR2(1) | Campo para definir se irá incluir os vales para fechamento do Rca | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
