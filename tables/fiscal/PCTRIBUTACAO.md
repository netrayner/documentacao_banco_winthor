# 📊 Tabela: PCTRIBUTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CONSUMIDOR_FINAL | VARCHAR2(1) | Define se é consumidor final Sim (S) ou Não (N) | OPERACIONAL | — |
| CODIGO_TRIBUTACAO | NUMBER(10,0) | Código sequencial do tributo | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO_TRIBUTACAO | VARCHAR2(100) | Descrição da tributação | OPERACIONAL | — |
| TIPO_IMPOSTO | VARCHAR2(6) | Tipo do imposto que está sendo cadastrado, CBSIBS ou IS | OPERACIONAL | — |
| LOCAL_CONSUMO | VARCHAR2(7) | Responsável por armazenar o local de consumo da tributação, poder BR as UF ou o código do município. | OPERACIONAL | — |
| TIPO_OPERACAO | VARCHAR2(1) | Define se é operação de Entrada(E) ou Saída(S) | OPERACIONAL | — |
| DEVOLUCAO | VARCHAR2(1) | Define se é uma operação especifica de devolução Sim (S) ou Não (N) | OPERACIONAL | — |
| TIPO_EMPRESA | VARCHAR2(4) | Define o tipo de operação das empresas conforme cadastro na 302 | OPERACIONAL | — |
| TIPO_PESSOA | VARCHAR2(1) | Define se é pessoa física F ou jurídica J | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Define se é do tipo contribuinte Sim (S) ou Não (N) | OPERACIONAL | — |
| ORGAO_PUBLICO | VARCHAR2(1) | Define se é órgão publico Sim (S) ou Não (N) | OPERACIONAL | — |
| BASE_CALCULO | VARCHAR2(200) | Define a base de cálculo que vem do cadastro de formula | OPERACIONAL | — |
| ALIQUOTA | VARCHAR2(200) | Define a alíquota do imposto que vem do cadastro de formula | OPERACIONAL | — |
| CST | VARCHAR2(3) | CST referente a nova tributação do CBS, IBS E IS | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Classificação Tributária do IBS e da CBS; os três primeiros dígitos são idênticos ao CST-IBS/CBS | OPERACIONAL | — |
| ORIGEM_MERCADORIA | VARCHAR2(30) | Origem da mercadoria disponível da 238 | OPERACIONAL | — |
| TIPO_MERC | VARCHAR2(100) | Tipo da mercadoria disponível na 238 | OPERACIONAL | — |
| DTINICIO_VIGENCIA | DATE | Data de inicio da vigência | OPERACIONAL | — |
| DTFIM_VIGENCIA | DATE | Data de fim da vigência | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status da tributação Ativo ou Inativo | OPERACIONAL | — |
| VALOR_ALIQUOTA | NUMBER(10,4) | Valor da alíquota do tributo | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro na tabela. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro na tabela. | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data de inativação do registro. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da exclusão do registro | OPERACIONAL | — |
| SOMATOTALNF | VARCHAR2(1) | Define se o campo irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| TIPO_LOCAL_CONSUMO | VARCHAR2(2) | Define o tipo do local de consumo, que pode ser Geral(G) ou Município(M) | OPERACIONAL | — |
| LOCAL_CONSUMO_GERAL | VARCHAR2(2) | Define qual UF será o local de consumo | OPERACIONAL | — |
| LOCAL_CONSUMO_MUNICIPIO | NUMBER(10,0) | Define o município que será o local de consumo | OPERACIONAL | — |
| PERC_CBS | NUMBER(7,4) | Percentual do CBS | OPERACIONAL | — |
| PERC_RED_CBS | NUMBER(7,4) | Percentual de redução da aliquota do CBS | OPERACIONAL | — |
| PERC_IBS_UF | NUMBER(7,4) | Percentual do IBS competência UF | OPERACIONAL | — |
| PERC_RED_IBS_UF | NUMBER(7,4) | Percentual de redução da alíquota do IBS competência da UF | OPERACIONAL | — |
| PERC_IBS_MUN | NUMBER(7,4) | Percentual do IBS competência do município. | OPERACIONAL | — |
| PERC_RED_IBS_MUN | NUMBER(7,4) | Percentual de redução da alíquota do IBS competência do município. | OPERACIONAL | — |
| PERC_IS | NUMBER(7,4) | Percentual do Imposto Seletivo | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| TIPO_DOCUMENTO | VARCHAR2(200) | Responsável por armazenar os tipos de documentos ficais aceitos na tributação | OPERACIONAL | — |
| CODTRIBREGULAR | NUMBER(10,0) | Codigo de tributacao regular | OPERACIONAL | — |
| PERC_DIFERIMENTO_IBS_MUN | NUMBER(7,4) | Percentual do diferimento referente ao IBS Mun | OPERACIONAL | — |
| PERC_DIFERIMENTO_IBS_UF | NUMBER(7,4) | Percentual do diferimento referente ao IBS UF | OPERACIONAL | — |
| PERC_DIFERIMENTO_CBS | NUMBER(7,4) | Percentual do diferimento referente ao CBS | OPERACIONAL | — |
| CODTIPOCREDPRES | NUMBER(2,0) | Define qual a regra de crédito presumido será utilizada | OPERACIONAL | — |
| PERCCREDPRESIBS | NUMBER(7,4) | Percentual IBS. Aplicado sobre a base de cálculo. | OPERACIONAL | — |
| PERCCREDPRESCBS | NUMBER(7,4) | Percentual CBS. Aplicado sobre a base de cálculo. | OPERACIONAL | — |
| BONIFICACAOTRIBUTADA | VARCHAR2(1) | Define se a tributação selecionada, que geralmente é isenta irá tributar a operação de bonificação | OPERACIONAL | — |
| CODIGOTRIBUTACAO_BONIFICADA | NUMBER(10,0) | Define o código da tributação que é do tipo bonificação, mas tributada | OPERACIONAL | — |
| TIPOCALC_IS | NUMBER(2,0) | Tipo do Cálculo do IS | OPERACIONAL | — |
| ADREM_IS | NUMBER(18,6) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
