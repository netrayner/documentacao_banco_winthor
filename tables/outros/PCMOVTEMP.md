# 📊 Tabela: PCMOVTEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| UFFILIAL | VARCHAR2(2) | UF da Filial | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Código do produto | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(60) | Descrição do produto | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Nomeclatura Comum do Mercosul | OPERACIONAL | — |
| UNIDADEENT | VARCHAR2(2) | Unidade da NF entrada | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Quantidade Produto | OPERACIONAL | — |
| NUMNOTAENT | NUMBER(10,0) | Número da nota fisal de entrada | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número Transação da entrada | OPERACIONAL | — |
| DATAENT | DATE | Data da Entrada | OPERACIONAL | — |
| CODFORNEC | NUMBER(10,0) | Código do cliente da NF entrada | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Descrição do cliente da NF entrada | OPERACIONAL | — |
| UFENT | VARCHAR2(2) | UF do fornecedor | OPERACIONAL | — |
| CONTRIBUINTEENT | VARCHAR2(1) | Cliente é contribuinte | OPERACIONAL | — |
| CONSUMIDORFINALENT | VARCHAR2(1) | Cliente é consumidor final | OPERACIONAL | — |
| FINALIDADENFEENT | VARCHAR2(1) | Finalidade da Nfe de entrada | OPERACIONAL | — |
| CHAVENFEENT | VARCHAR2(45) | Chave NFE NF entrada | OPERACIONAL | — |
| CHAVECTEENT | VARCHAR2(45) | Chave CTE NF Entrada | OPERACIONAL | — |
| ESPECIEENT | VARCHAR2(2) | Espécie NF entrada | OPERACIONAL | — |
| SERIEENT | VARCHAR2(3) | Série NF entrada | OPERACIONAL | — |
| MODELOENT | VARCHAR2(2) | Modelo NF entrada | OPERACIONAL | — |
| CODFISCALENT | NUMBER(8,0) | Código Fiscal Entrada | OPERACIONAL | — |
| CODOPERENT | VARCHAR2(2) | Código Operação Entrada | OPERACIONAL | — |
| QTCONTENT | NUMBER(20,6) | Quantidade produto NF entrada | OPERACIONAL | — |
| PUNITCONTENT | NUMBER(20,6) | Preço unitário entrada | OPERACIONAL | — |
| VLBASEICMSENT | NUMBER(20,6) | Valor da Base de ICMS entrada | OPERACIONAL | — |
| PERICMSENT | NUMBER(10,2) | Alíquota de ICMS da entrada | OPERACIONAL | — |
| VLICMSENT | NUMBER(20,6) | Valor ICMS da entrada | OPERACIONAL | — |
| VLBASESTENT | NUMBER(20,6) | Valor da Base de ST NF entrada | OPERACIONAL | — |
| VLSTENT | NUMBER(20,6) | Valor ST dentro da NF Entrada | OPERACIONAL | — |
| VLSTGUIENT | NUMBER(20,6) | Valor ST fora da NF entrada | OPERACIONAL | — |
| VLIPIENT | NUMBER(20,6) | Valor do IPI da NF entrada | OPERACIONAL | — |
| VLDESCONTOENT | NUMBER(20,6) | Valro do Desconto NF entrada | OPERACIONAL | — |
| VLBASEPISCOFINSENT | NUMBER(20,6) | Valor da Base do PIS/COFINS da entrada | OPERACIONAL | — |
| ALIQPISENT | NUMBER(10,2) | Alíquota do PIS da NF entrada | OPERACIONAL | — |
| VLPISENT | NUMBER(20,6) | Valor do PIS da NF entrada | OPERACIONAL | — |
| ALIQCOFINSENT | NUMBER(10,2) | Alíquota do COFINS da NF entrada | OPERACIONAL | — |
| VLCOFINSENT | NUMBER(20,6) | Valor do COFINS da NF entrada | OPERACIONAL | — |
| ALIQIVAENT | NUMBER(10,2) | Alíquota de ICMS NF entrada | OPERACIONAL | — |
| ALIQINTERNAENT | NUMBER(10,2) | Alíquota Interna entrada | OPERACIONAL | — |
| ALIQEXTERNAENT | NUMBER(10,2) | Alíquota Externa entrada | OPERACIONAL | — |
| UNIDADESAI | VARCHAR2(2) | Unidade da NF saída | OPERACIONAL | — |
| NUMTRANSENT_ULTENT | NUMBER(10,0) | Número de transação da última entrada vinculada a saída | OPERACIONAL | — |
| NUMNOTASAI | NUMBER(10,0) | Número da nota fisal de saída | OPERACIONAL | — |
| NUMTRANSSAI | NUMBER(10,0) | Número Transação da saída | OPERACIONAL | — |
| DATASAI | DATE | Data da saída | OPERACIONAL | — |
| CODCLI | NUMBER(10,0) | Código do cliente da NF saída | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Descrição do cliente da NF saída | OPERACIONAL | — |
| UFSAI | VARCHAR2(2) | UF do cliente | OPERACIONAL | — |
| CONTRIBUINTESAI | VARCHAR2(1) | Fornecedor é contribuinte | OPERACIONAL | — |
| CONSUMIDORFINALSAI | VARCHAR2(1) | Fornecedor é consumidor final | OPERACIONAL | — |
| FINALIDADENFESAI | VARCHAR2(1) | Finalidade da Nfe de saída | OPERACIONAL | — |
| ORGAOPUBSAI | VARCHAR2(1) | Fornecedor é órgão público | OPERACIONAL | — |
| CHAVENFESAI | VARCHAR2(45) | Chave NFE NF saída | OPERACIONAL | — |
| CHAVECTESAI | VARCHAR2(45) | Chave CTE NF saída | OPERACIONAL | — |
| ESPECIESAI | VARCHAR2(2) | Espécie NF saída | OPERACIONAL | — |
| SERIESAI | VARCHAR2(3) | Série NF saída | OPERACIONAL | — |
| MODELOSAI | VARCHAR2(2) | Modelo NF saída | OPERACIONAL | — |
| CODFISCALSAI | NUMBER(8,0) | Código Fiscal saída | OPERACIONAL | — |
| CODOPERSAI | VARCHAR2(2) | Código Operação saída | OPERACIONAL | — |
| QTCONTSAI | NUMBER(20,6) | Quantidade produto NF saída | OPERACIONAL | — |
| PUNITCONTSAI | NUMBER(20,6) | Preço unitário saída | OPERACIONAL | — |
| VLBASEICMSSAI | NUMBER(20,6) | Valor da Base de ICMS saída | OPERACIONAL | — |
| PERICMSSAI | NUMBER(10,2) | Alíquota de ICMS da saída | OPERACIONAL | — |
| VLICMSSAI | NUMBER(20,6) | Valor ICMS da saída | OPERACIONAL | — |
| VLSTSAI | NUMBER(20,6) | Valor ST dentro da NF saída | OPERACIONAL | — |
| VLSTGUISAI | NUMBER(20,6) | Valor ST fora da NF saída | OPERACIONAL | — |
| VLIPISAI | NUMBER(20,6) | Valor do IPI da NF saída | OPERACIONAL | — |
| VLDESCONTOSAI | NUMBER(20,6) | Valro do Desconto NF saída | OPERACIONAL | — |
| VLBASEPISCOFINSSAI | NUMBER(20,6) | Valor da Base do PIS/COFINS da saída | OPERACIONAL | — |
| ALIQPISSAI | NUMBER(10,2) | Alíquota do PIS da NF saída | OPERACIONAL | — |
| VLPISSAI | NUMBER(20,6) | Valor do PIS da NF saída | OPERACIONAL | — |
| ALIQCOFINSSAI | NUMBER(10,2) | Alíquota do COFINS da NF saída | OPERACIONAL | — |
| VLCOFINSSAI | NUMBER(20,6) | Valor do COFINS da NF saída | OPERACIONAL | — |
| ALIQIVASAI | NUMBER(10,2) | Alíquota de IVA NF saída | OPERACIONAL | — |
| ALIQINTERNASAI | NUMBER(10,2) | Alíquota Interna saída | OPERACIONAL | — |
| ALIQEXTERNASAI | NUMBER(10,2) | Alíquota Externa saída | OPERACIONAL | — |
| ALIQUOTACAD | NUMBER(10,2) | Alíquota de cadastro | OPERACIONAL | — |
| VLICMS | NUMBER(20,6) | Valor do ICMS | OPERACIONAL | — |
| VLRESSARCIMENTO | NUMBER(20,6) | Valor do Ressarcimento ou impostos diversos | OPERACIONAL | — |
| ALIQUOTA | NUMBER(10,2) | Valor de Alíquota a ser usado em qualquer rotina | OPERACIONAL | — |
| VLRESSARCIMENTOUNIT | NUMBER(20,6) | Valor Unitário do Ressarcimento ou impostos diversos | OPERACIONAL | — |
| VLTOTALIMPOSTO | NUMBER(20,6) | Valor total do imposto | OPERACIONAL | — |
| VLVALOR | NUMBER(20,6) | Valor a ser usado em qualquer rotina | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(10) | Tipo de Registro da tabela temporário - Pode ser usado por qualquer rotina usando o tipo de registro para identificar o registro e ser excluído e incluído quando necessário | OPERACIONAL | — |
| VLIMPOSTO | NUMBER(20,6) | Valor do imposto | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir Valor do ICMS na Base de Cálculo do PIS/COFINS | OPERACIONAL | — |
| CHAVENFEULTENT | VARCHAR2(44) | Chave da nfe da última entrada filial origem | OPERACIONAL | — |
| NUMTRANSENTULTENT | NUMBER(10,0) | Número da transação da última entrada filial origem | OPERACIONAL | — |
| NUMNFULTENT | NUMBER(10,0) | Número da nota da última entrada filial origem | OPERACIONAL | — |
| CODFORNECULTENT | NUMBER(6,0) | Código do fornecedor da última filial origem | OPERACIONAL | — |
| SERIEULTENT | VARCHAR2(3) | Série da nota da última filial origem | OPERACIONAL | — |
| NUMSEQENTULTENT | NUMBER(5,0) | Número seqencial de entrada do item da filial origem | OPERACIONAL | — |
| CODFILIALULTENT | VARCHAR2(2) | Código da filial origem informado na tela para consulta | OPERACIONAL | — |
| QTDEVOL | NUMBER(18,6) | Identificador de quantidade devolvida | OPERACIONAL | — |
| STATUS | VARCHAR2(6) | Identificação do status do lançamento se A , AB ou B | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(6) | Código da filial | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(6) | Situação Tributaria | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Codigo da operacao para identificar lancamento de entrada e saida | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Vlr Base do icms | OPERACIONAL | — |
| PAUTA | NUMBER(18,6) | Vlr de Pauta | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Vlr.Unitario do item | OPERACIONAL | — |
| ST | NUMBER(18,6) | Vlr de ST (Substituicao tributaria) | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | Vlr.ST BCR | OPERACIONAL | — |
| VLDESPADICIONAL | NUMBER(18,6) | Vlr.Despesa Adicional | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Vlr. ICMS BCR | OPERACIONAL | — |
| VLPAUTA2 | NUMBER(18,6) | Valor. Pauta 2 | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Vlr.Pauta icms antecipado | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | Percentual de Icms | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Identificacao do codigo fiscal | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da nota fiscal | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Numero sequencia | OPERACIONAL | — |
| NUMSEQENT | NUMBER(20,0) | Numero sequencia da entrada | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(18,0) | Numero de identificacao do item | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transacao de saida | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do documento | OPERACIONAL | — |
| DTMOV | DATE | Data do item | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Indentificação do Tipo da Entrada | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Base de calculo do ST | OPERACIONAL | — |
| VLBASESTFORANF | NUMBER(18,6) | Base de calculo do ST fora NF | OPERACIONAL | — |
| PERCIVA | NUMBER(18,6) | Percentual do Iva | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor Desconto | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual do ST | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
