# 📊 Tabela: PCFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| FORNECEDOR | VARCHAR2(60) | Fornecedor | OPERACIONAL | — |
| REPRES | VARCHAR2(40) | Representante | OPERACIONAL | — |
| CONTATO | VARCHAR2(40) | Contato | OPERACIONAL | — |
| ENDER | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| CIDADE | VARCHAR2(15) | Cidade | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | UF | OPERACIONAL | — |
| CEP | VARCHAR2(11) | CEP | OPERACIONAL | — |
| TELREP | VARCHAR2(20) | Telefone | OPERACIONAL | — |
| TELFAB | VARCHAR2(20) | Fone | OPERACIONAL | — |
| TELEXREP | VARCHAR2(20) | Celular | OPERACIONAL | — |
| TELEXFAB | VARCHAR2(20) | Telefax | OPERACIONAL | — |
| IE | VARCHAR2(15) | Inscrição Estadual | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CNPJ/CPF | OPERACIONAL | — |
| FAXREP | VARCHAR2(20) | Fax | OPERACIONAL | — |
| FAXFAB | VARCHAR2(20) | Fax | OPERACIONAL | — |
| BAIRRO | VARCHAR2(20) | Bairro | OPERACIONAL | — |
| PRAZOENTREGA | NUMBER(4,0) | Prazo entrega - Lead Time (dias) | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Bloqueado | OPERACIONAL | — |
| DTBLOQUEIO | DATE | Data | OPERACIONAL | — |
| OBS | VARCHAR2(20) | Observação | OPERACIONAL | — |
| REVENDA | VARCHAR2(1) | Revenda | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Cód.Cliente | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Comprador | OPERACIONAL | — |
| REP_CONTATO | VARCHAR2(10) | Contato | OPERACIONAL | — |
| REP_ENDERECO | VARCHAR2(23) | Endereço | OPERACIONAL | — |
| REP_BAIRRO | VARCHAR2(13) | Bairro | OPERACIONAL | — |
| REP_CIDADE | VARCHAR2(15) | Cidade | OPERACIONAL | — |
| REP_UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| REP_CEP | NUMBER(8,0) | CEP | OPERACIONAL | — |
| EXCLUIDO | VARCHAR2(1) | Excluido | OPERACIONAL | — |
| LEDTIME | NUMBER(4,0) | Ledtime | OPERACIONAL | — |
| COBERTURA | NUMBER(4,0) | Cobertura | OPERACIONAL | — |
| REGIONAL | VARCHAR2(1) | Regional | OPERACIONAL | — |
| CENTRALIZACAO | VARCHAR2(1) | Centralização | OPERACIONAL | — |
| DTCADASTRO | DATE | Data Cadastro | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data Exclusão | OPERACIONAL | — |
| OBS2 | VARCHAR2(35) | Observação | OPERACIONAL | — |
| PRAZOMIN | NUMBER(4,0) | Prazo mín. pagto(dias) | OPERACIONAL | — |
| DESCPAGTODUP | VARCHAR2(1) | Aceita negociar desconto para pagamento antecipado (Permitido apenas após recebimento da mercadoria) | OPERACIONAL | — |
| ENDERCOB | VARCHAR2(40) | Endereço de cobrança | OPERACIONAL | — |
| BAIRROCOB | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| MUNICOB | VARCHAR2(40) | Município | OPERACIONAL | — |
| ESTCOB | VARCHAR2(2) | Estado | OPERACIONAL | — |
| CEPCOB | VARCHAR2(11) | CEP | OPERACIONAL | — |
| TELCOB | VARCHAR2(13) | Telefone | OPERACIONAL | — |
| ESTRATEGICO | VARCHAR2(1) | Estratégico (Para Filtrar Rel. Gerenciais) | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Observações | OPERACIONAL | — |
| CODDEPTO | NUMBER(6,0) | Departamento | OPERACIONAL | — |
| CODFORNECPRINC | NUMBER(6,0) | Cod.Fornec.Princ | OPERACIONAL | — |
| CONTATOCOM | VARCHAR2(40) | Supervisor/Gerente | OPERACIONAL | — |
| TELEFONECOM | VARCHAR2(20) | Telefone | OPERACIONAL | — |
| CONTATOADM | VARCHAR2(40) | Contato Administrativo | OPERACIONAL | — |
| TELEFONEADM | VARCHAR2(20) | Telefone | OPERACIONAL | — |
| DIASEMANAATEND | NUMBER(2,0) | Dia semana atend | OPERACIONAL | — |
| PERIOCIDADEATEND | NUMBER(4,0) | Periocidadeatend | OPERACIONAL | — |
| DTPROXATEND | DATE | Dt prox atend | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe venda | OPERACIONAL | — |
| CLASSEMC | VARCHAR2(1) | Classe MC | OPERACIONAL | — |
| CLASSEESTOQUE | VARCHAR2(1) | Classe Estoque | OPERACIONAL | — |
| CLASSECOMPRA | VARCHAR2(1) | Classe Compra | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | E-Mail | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Condições Pagto. 1 | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Condições Pagto. 2 | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Condições Pagto. 3 | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Condições Pagto. 4 | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Condições Pagto. 5 | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Condições Pagto. 6 | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(12,4) | % Desp. financ. (Vendor) | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(12,4) | % Desc. financ. duplic. | OPERACIONAL | — |
| NUMBANCODOC | NUMBER(4,0) | Nº Banco | OPERACIONAL | — |
| NUMAGENCIADOC | NUMBER(6,0) | Agência | OPERACIONAL | — |
| NUMCCORRENTEDOC | VARCHAR2(15) | Conta Corrente | OPERACIONAL | — |
| FANTASIA | VARCHAR2(60) | Fantasia | OPERACIONAL | — |
| NUMDEPIRRF | NUMBER(4,0) | Nº Dependentes IRRF: | OPERACIONAL | — |
| VALORDEDUCAOIRRF | NUMBER(14,2) | Vl Dedução para IRRF: | OPERACIONAL | — |
| RG | VARCHAR2(20) | RG | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Distribuidora | OPERACIONAL | — |
| VLFRETEKG | NUMBER(12,4) | Valor do frete/KG | OPERACIONAL | — |
| PERCOUTROSCUSTOSFRETE | NUMBER(5,2) | Percoutroscustosfrete | OPERACIONAL | — |
| DISTRIB | VARCHAR2(1) | Distrib.Exclusivo | OPERACIONAL | — |
| INSCESTRANGEIRA | NUMBER(15,0) | Insc. entrangeira | OPERACIONAL | — |
| INDUSTRIALOCAL | VARCHAR2(1) | Indústria local | OPERACIONAL | — |
| GRUPOCAMPANHA | NUMBER(6,0) | Grupo Campanha | OPERACIONAL | — |
| PERCMAXBONIFIC | NUMBER(5,2) | Percmaxbonific | OPERACIONAL | — |
| PERCPISRED | NUMBER(5,2) | Percpisred | OPERACIONAL | — |
| SUFRAMA | VARCHAR2(1) | Fornecedor Suframa | OPERACIONAL | — |
| CODPRODUTORRURAL | VARCHAR2(20) | Inscrição do Prod. Rural | OPERACIONAL | — |
| DVAG | VARCHAR2(2) | DvAg | OPERACIONAL | — |
| DVCC | VARCHAR2(2) | DvCC | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Emitir pedido na unidade master | OPERACIONAL | — |
| SUPERVISORVERBA | VARCHAR2(40) | Supervisor | OPERACIONAL | — |
| CONTATOVERBA | VARCHAR2(40) | Contato | OPERACIONAL | — |
| CPFCONTATOVERBA | VARCHAR2(18) | CPF | OPERACIONAL | — |
| RGCONTATOVERBA | VARCHAR2(20) | RG | OPERACIONAL | — |
| REP_DTANIVERSARIO | DATE | Data Aniversário | OPERACIONAL | — |
| ADM_CONTATO | VARCHAR2(40) | Contato | OPERACIONAL | — |
| ADM_DTANIVERSARIO | DATE | Data Aniversário | OPERACIONAL | — |
| ADM_ENDERECO | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| ADM_BAIRRO | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| ADM_CIDADE | VARCHAR2(40) | Cidade | OPERACIONAL | — |
| ADM_UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| ADM_CEP | NUMBER(8,0) | CEP | OPERACIONAL | — |
| COM_CONTATO | VARCHAR2(40) | Contato | OPERACIONAL | — |
| COM_DTANIVERSARIO | DATE | Data Aniversário | OPERACIONAL | — |
| COM_ENDERECO | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| COM_BAIRRO | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| COM_CIDADE | VARCHAR2(40) | Cidade | OPERACIONAL | — |
| COM_UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| COM_CEP | NUMBER(8,0) | CEP | OPERACIONAL | — |
| TRANSPORTEPROPRIO | VARCHAR2(1) | Transporte próprio | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(12,2) | Valor do pedágio | OPERACIONAL | — |
| PERGRIS | NUMBER(8,4) | % GRIS | OPERACIONAL | — |
| ICMSSOBRETXMINIMA | VARCHAR2(1) | ICMS sobre taxa minima | OPERACIONAL | — |
| GATILHO | NUMBER(12,4) | Peso limite (gatilho) | OPERACIONAL | — |
| TIPOCALCFRETE | NUMBER(2,0) | Tipo de cálculo de frete | OPERACIONAL | — |
| TAXA0 | NUMBER(8,4) | Taxa à vista | OPERACIONAL | — |
| TAXA7 | NUMBER(8,4) | Taxa 7 dias | OPERACIONAL | — |
| TAXA14 | NUMBER(8,4) | Taxa 14 dias | OPERACIONAL | — |
| TAXA21 | NUMBER(8,4) | Taxa 21 dias | OPERACIONAL | — |
| TAXA28 | NUMBER(8,4) | Taxa 28 dias | OPERACIONAL | — |
| TAXA35 | NUMBER(8,4) | Taxa 35 dias | OPERACIONAL | — |
| TAXA42 | NUMBER(8,4) | Taxa 42 dias | OPERACIONAL | — |
| DTULTCONTATOCOB | DATE | Dt ult contato cob | OPERACIONAL | — |
| CODFUNCULTCONTATOCOB | NUMBER(8,0) | Cod func ult contato cob | OPERACIONAL | — |
| DTPROXCONTATOCOB | DATE | Dt prox contato cob | OPERACIONAL | — |
| CODMUNICIPIO | NUMBER(10,0) | Cód. Municipio/IBGE: | OPERACIONAL | — |
| COM_EMAIL | VARCHAR2(100) | E-Mail | OPERACIONAL | — |
| REP_EMAIL | VARCHAR2(100) | E-Mail | OPERACIONAL | — |
| SUP_EMAIL | VARCHAR2(100) | E-Mail | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade | OPERACIONAL | — |
| TIPOFORNEC | VARCHAR2(1) | Tipo fornecedor | OPERACIONAL | — |
| UTILIZADESCCALCIPI | VARCHAR2(1) | Utiliza descontos para cálculo do IPI | OPERACIONAL | — |
| UTILIZAFRETECALCIPI | VARCHAR2(1) | Utiliza frete calc IPI | OPERACIONAL | — |
| VLMINPEDCOMPRA | NUMBER(10,2) | Vl. mín. pedido compra | OPERACIONAL | — |
| SUP_CELULAR | VARCHAR2(20) | Celular | OPERACIONAL | — |
| COM_CELULAR | VARCHAR2(20) | Celular | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDICM | VARCHAR2(1) | Deduzir Suframa Crédito ICMS | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDPIS | VARCHAR2(1) | Deduzir Suframa Crédito PIS/COFINS | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCICMS | VARCHAR2(1) | Considera Outras Desp.(Selo) p/Calc. ICMS | OPERACIONAL | — |
| CALCSUFRAMASOBREPLIQUIDO | VARCHAR2(1) | Deduzir Descontos p/Calc. Suframa | OPERACIONAL | — |
| DEDUZIRSUFRAMABCSTALIQ1 | VARCHAR2(1) | Deduzir Suframa Base ST Aliquota Interna | OPERACIONAL | — |
| CALCIPICOMDESC | VARCHAR2(1) | Utiliza Descontos para Cálculo do IPI | OPERACIONAL | — |
| CALCIPICOMFRETENF | VARCHAR2(1) | Utiliza Frete CIF para Cálculo do IPI | OPERACIONAL | — |
| SOMAFRETEFOBNOSTFORANF | VARCHAR2(1) | Soma frete FOB no ST Guia | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(20) | Tipo de pagamento | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Considera IPI para cálculo PIS/COFINS | OPERACIONAL | — |
| ACEITAENTREGAANCECIP | VARCHAR2(1) | Aceita Entrega Antecipada | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Cidade IBGE ¿ Código da cidade IBGE, onde ao ser preenchido, no momento da gravação do cadastro, será atualizado os campos: Cidade, Cód.Município IBGE, UF e País conforme cadastro de cidade rotina 577. | OPERACIONAL | — |
| UTILIZAFRETECALCICMS | VARCHAR2(1) | Considera FRETE para cálculo ICMS | OPERACIONAL | — |
| TIPOFRETECIFFOB | VARCHAR2(1) | Tipo frete | OPERACIONAL | — |
| DESTACASELONF | VARCHAR2(1) | Destaca Selo na Nota Fiscal | OPERACIONAL | — |
| UTILIZAPERCBON | VARCHAR2(1) | Utilizar percentual de bonitifcação por fornecedor | OPERACIONAL | — |
| PERCBONDIN | NUMBER(12,2) | Dinheiro | OPERACIONAL | — |
| PERCBONMERC | NUMBER(12,2) | Mercadoria | OPERACIONAL | — |
| PERCCOMISSAO | NUMBER(12,2) | Percentual de comissão | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCIPI | VARCHAR2(1) | Utilizado na rotina 209 e 1301, caso o valor seja igual a "S" será utilizado o valor de outras despesas para cálculo de IPI. | OPERACIONAL | — |
| VLLIMITEFRETEMIN | NUMBER(18,6) | Valor limite NF | OPERACIONAL | — |
| PERCFLUVIAL | NUMBER(6,4) | % acréscimo fluvial | OPERACIONAL | — |
| CODCONTALANCFRETE | NUMBER(6,0) | Conta lançamento do frete | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(12,2) | Outras verbas | OPERACIONAL | — |
| UTILIZADESCCALCST | VARCHAR2(1) | Esse campo será utilizada pelas rotinas de pedido de compra, fornecedor e entrada de mercadoria quando esse campo possuir o valor igual a [S] os descontos comerciais serão utilizados Substituição Tributária (ST). | OPERACIONAL | — |
| UTILIZADESCCALCICMS | VARCHAR2(1) | Esse campo será utilizada pelas rotinas de pedido de compra, fornecedor e entrada de mercadoria quando esse campo possuir o valor igual a [S] os descontos comerciais serão utilizados ICMS. | OPERACIONAL | — |
| CONSIPICALCBASEST | VARCHAR2(1) | Considera IPI Calc. Base ST | OPERACIONAL | — |
| CONSIPICALCBASECREPRES | VARCHAR2(1) | Considera IPI Calc. Base Créd Presumido | OPERACIONAL | — |
| CLASSE | VARCHAR2(1) | Classe do Fornecedor. | OPERACIONAL | — |
| EREABASTECIMENTO | VARCHAR2(1) | Indica se é de reabastecimento. | OPERACIONAL | — |
| EREDESPACHO | VARCHAR2(1) | Indica que transportadora é redespacho. | OPERACIONAL | — |
| CODPARCELA | NUMBER(6,0) | Código da Parcela. | OPERACIONAL | — |
| REP_OBS | VARCHAR2(2000) | Campo de observação do representante. | OPERACIONAL | — |
| CALCIPICOMFRETEFOB | VARCHAR2(1) | . | OPERACIONAL | — |
| DTIMPORTINTEGRACAO | DATE | Data da última importação do registro na filial de destino da informação. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro no banco de dados. | OPERACIONAL | — |
| USAPERCALTERCUSTOENT | VARCHAR2(1) | Utiliza o percentual de custo na entrada. | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | Campo para armazenar o tipo de pessoa (F-Física ou J-Jurídica). | OPERACIONAL | — |
| PERCIRRF | NUMBER(4,2) | Campo para armazenar alíquota do IRRF. | OPERACIONAL | — |
| CODCONTAIRRF | NUMBER(10,0) | Campo para armazenar código da conta de despesa para o IRRF. | OPERACIONAL | — |
| PERCISS | NUMBER(4,2) | Campo para armazenar alíquota do ISS. | OPERACIONAL | — |
| CODCONTAISS | NUMBER(10,0) | Campo para armazenar código da conta de despesa para o ISS. | OPERACIONAL | — |
| CODCONTACSRF | NUMBER(10,0) | Campo para armazenar código da conta de despesa para o CSRF. | OPERACIONAL | — |
| CODCONTAINSS | NUMBER(10,0) | Campo para armazenar código da conta de despesa para o INSS. | OPERACIONAL | — |
| EXIGEREDESPACHO | VARCHAR2(1) | Transportadora exige redespacho. | OPERACIONAL | — |
| PERFRETEVALOR | NUMBER(12,4) | Indica o valor percentual frete. | OPERACIONAL | — |
| CONSOLIDARDIFPRECOVERBA | VARCHAR2(1) | Consolidar verba de diferença de preço. | OPERACIONAL | — |
| PERCIMPPRODUTORURAL | NUMBER(12,4) | Indica o percentual do imposto do produtor rural. | OPERACIONAL | — |
| INSCMUNICIP | VARCHAR2(15) | Número da inscrição municipal. | OPERACIONAL | — |
| USAPERCICMSNAALIQEXTST | VARCHAR2(1) | Considera frete FOB para o calculo do ICMS antecipado. | OPERACIONAL | — |
| CONSFRETEFOBCALCICMSANTECIP | VARCHAR2(1) | Considera frete FOB para o calculo do ICMS antecipado. | OPERACIONAL | — |
| IEST | VARCHAR2(15) | Indica a inscrição estadual para fornecedor substituto tribuário. | OPERACIONAL | — |
| CODFORNECSTGUIA | NUMBER(6,0) | Indica o código fornecedor ST guia. | OPERACIONAL | — |
| USANUMNEGOCIACAO | VARCHAR2(1) | Indica se utiliza o número de negociação. | OPERACIONAL | — |
| ISENTOST | VARCHAR2(1) | Indica o fornecedor isento de ST. | OPERACIONAL | — |
| CODUSUARIOWINTHOR | NUMBER(8,0) | Indica o código do usuário do sistema Winthor vinculado ao fornecedor. | OPERACIONAL | — |
| DTULTALTERSRVPRC | DATE | Indica a data da ultima alteração nesta tabela. | OPERACIONAL | — |
| CALCSTGUIAALIQEXT | VARCHAR2(1) | Indica se calcula ST guia alíquota externa. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(8,0) | Indica o código da transportadora do frete. | OPERACIONAL | — |
| CALCULARIPIPESOLIQ | VARCHAR2(1) | Calcula IPI com base no peso líquido. | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Indica optante pelo simples nacional. | OPERACIONAL | — |
| COMPLEMENTOEND | VARCHAR2(80) | Indica o complemento do endereço. | OPERACIONAL | — |
| NUMEROEND | VARCHAR2(6) | Indica o numero do endereço. | OPERACIONAL | — |
| CODPARCELASTGUIA | NUMBER(6,0) | Indica o código parcela ST guia. | OPERACIONAL | — |
| CAE | VARCHAR2(30) | Indica o código nacional atividade economica. | OPERACIONAL | — |
| GERACREDDIFPRECO | VARCHAR2(1) | Gera crédito diferença de preço. | OPERACIONAL | — |
| UTILIZAOUTDESPCALCSUFRAMA | VARCHAR2(1) | Utiliza outras despesa para calculo do desconto SUFRAMA. | OPERACIONAL | — |
| CONSSTNFPISCOFINS | VARCHAR2(1) | Considerar o ST NF na base de cálculo do PIS/COFINS. | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do país do fornecedor. | OPERACIONAL | — |
| CLASSIFICTIPOFORNEC | VARCHAR2(1) | Classifica o tipo do fornecedor comercial. | OPERACIONAL | — |
| TRANSPAUTONOMO | VARCHAR2(1) | Informa se a transportadora é autônoma ou não. | OPERACIONAL | — |
| REP_NEXTELID | VARCHAR2(18) | ID Nextel do Representante do Fornecedor. | OPERACIONAL | — |
| PERCPISNFSERVICO | NUMBER(6,2) | Percentual de PIS NF serviço. | OPERACIONAL | — |
| PERCCOFINSNFSERVICO | NUMBER(6,2) | Percentual de COFINS NF serviço. | OPERACIONAL | — |
| CODCONTAPIS | NUMBER(10,0) | Código conta PIS. | OPERACIONAL | — |
| CODCONTACOFINS | NUMBER(10,0) | Código conta COFINS. | OPERACIONAL | — |
| FORNECIMPORTACAO | NUMBER(3,0) | Código do tipo de fornecedor de importação. | OPERACIONAL | — |
| PESOMINTRANSP | NUMBER(12,4) | Peso mínimo que o frete transporta. | OPERACIONAL | — |
| TAXAEMISSAOCT | NUMBER(12,4) | Taxa de emissão de conhecimento de transporte. | OPERACIONAL | — |
| INSS | NUMBER(12,0) | Número do INSS do fornecedor. | OPERACIONAL | — |
| CGCAUX | VARCHAR2(20) | Campo auxiliar para armazenar o CGC sem formatação. | OPERACIONAL | — |
| CODCONTACONTABADIANTFOR | NUMBER(10,0) | Para atender a alteração ocorrida no contábil, para contabilização dos adiantamentos. | OPERACIONAL | — |
| CALCDESPFINPRAZOPGTO | VARCHAR2(1) | Calcular vendor por prazo de pagamento | OPERACIONAL | — |
| USAOUTRASDESPSEGUROPISCOFINS | VARCHAR2(1) | Somar outras despesas e seguros na base PIS/COFINS | OPERACIONAL | — |
| NUMALVARAANVISA | VARCHAR2(30) | Num Alvará ANVISA | OPERACIONAL | — |
| DTVENCALVARAANVISA | DATE | Data Validade Alvará ANVISA | OPERACIONAL | — |
| NUMALVARAFUNC | VARCHAR2(30) | Num Alvará Funcionamento | OPERACIONAL | — |
| DTVENCALVARAFUNC | DATE | Data Validade Alvará Funcionamento | OPERACIONAL | — |
| NUMALVARAPSICO | VARCHAR2(30) | Num Alvará Psicotrópico | OPERACIONAL | — |
| DTVENCALVARAPSICO | DATE | Data Validade Alvará Psicotrópico | OPERACIONAL | — |
| CRF | VARCHAR2(30) | Num CRF | OPERACIONAL | — |
| DTVENCCRF | DATE | Data Validade CRF | OPERACIONAL | — |
| PERPIS | NUMBER(6,2) | Percentual PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(6,2) | Percentual CONFINS | OPERACIONAL | — |
| CODSITTRIBPISCOFINSCONHEC | NUMBER(3,0) | Código Situação Tributaria PIS/COFINS conhecimento transporte | OPERACIONAL | — |
| USACREDPISCOFINSENTBONIFIC | VARCHAR2(1) | Fornecedor utiliza crédito PIS/COFINS entrada bonificada | OPERACIONAL | — |
| CONTRIBUINTEICMS | VARCHAR2(1) | Fornecedor é contribuinte ICMS | OPERACIONAL | — |
| RECALCTRIBENT | VARCHAR2(1) | Recalcula tributação do pedido de compra no momento da entrada NF | OPERACIONAL | — |
| CONSMAIORICMSVLPAUTA | VARCHAR2(1) | Calcula ICMS sobre Vl.Pauta maior valor(Importação). | OPERACIONAL | — |
| BLOQUEIOSEFAZFORNEC | VARCHAR2(1) | BLOQUEADO SEFAZ. | OPERACIONAL | — |
| DTBLOQUEIOSEFAZFORNEC | DATE | DATA BLOQUEIO SEFAZ. | OPERACIONAL | — |
| PERCINSS | NUMBER(5,2) | PERCENTUAL INSS. | OPERACIONAL | — |
| PERCCSRF | NUMBER(5,2) | PERCENTUAL CSRF. | OPERACIONAL | — |
| DEDFRETECIFCREDPRESICMS | VARCHAR2(1) | FRETE CIF CREDITO PRESUMIDO ICMS. | OPERACIONAL | — |
| EMITENFE | VARCHAR2(1) | IDENTIFICA SE O FORNECEDOR E EMITENTE DE NFE. | OPERACIONAL | — |
| ATUALIZASTULTENT | VARCHAR2(1) | Atualizar valores de ST da última entrada. | OPERACIONAL | — |
| CODCONTAB | VARCHAR2(12) | Cód. contábil | OPERACIONAL | — |
| NUMCASASDECREDUCAOICMS | NUMBER(2,0) | Campo usado para gravar a quantidade de casas decimais originarios do fornecedor | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| AVALIACAOVENDA | VARCHAR2(2) | Período utilizado no calculo da sugestão de compra. | OPERACIONAL | — |
| DTPROXCOMPRA | DATE | Data próxima compra | OPERACIONAL | — |
| DTULTCOMPRA | DATE | Data próxima compra | OPERACIONAL | — |
| PERIODICIDADECOMPRA | NUMBER(4,0) | Periodicidade de compras | OPERACIONAL | — |
| DIASAVALIACAOVENDA | NUMBER(4,0) | Avaliação venda | OPERACIONAL | — |
| CODGLN | NUMBER(13,0) | Código GLN - Número global de localização | OPERACIONAL | — |
| CODSITTRIBPISCOFINSSERVICO | NUMBER(3,0) | Código da situação tributária de Pis/Cofins para nota fiscal de serviço. | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| CONSSTGUIAPISCOFINS | VARCHAR2(1) | Considera ST Guia Base do PISCOFINS. | OPERACIONAL | — |
| CONCEDCREDPRES | VARCHAR2(1) | Concedente Crédito Presumido ¿ Informa se o fornecedor é concedente de crédito presumido | OPERACIONAL | — |
| USAFRETEFOBPORFORNEC | VARCHAR2(1) | Define se o Frete FOB é por Fornecedor, onde os valores serão definidos no cadastro do Fornecedor(Auto Peças). | OPERACIONAL | — |
| VLMINPEDREPOSICAO | NUMBER(15,2) | Vl. Mín. Pedido Reposição. | OPERACIONAL | — |
| GERAPEDBONIFIC | VARCHAR2(1) | Gera Pedido Bonificado Automático | OPERACIONAL | — |
| QTDIASVENCVERBAS | NUMBER(4,0) | Quantidade dias(Padrão) vencimento de verbas. | OPERACIONAL | — |
| TIPOFINANCDEVFORNEC | NUMBER(2,0) | Forma de Pagamento Devolução Fornecedor | OPERACIONAL | — |
| CFOPENTADJUD | NUMBER(8,0) | CFOP Adjudicação | OPERACIONAL | — |
| SITTRIBENTADJUD | VARCHAR2(3) | Sit.Tributária Adjudicação | OPERACIONAL | — |
| CFOPRESTITUICAO | NUMBER(8,0) | CFOP Restituição | OPERACIONAL | — |
| SITTRIBRESTITUICAO | VARCHAR2(3) | Sit.Tributária Restituição | OPERACIONAL | — |
| UTILIZAOUTDESPNFBASEST | VARCHAR2(1) | Caso este parâmetro esteja igual Sim,  o valor de Outras Despesas NF + Seguro, serão considerados na base de calculo do ST. | OPERACIONAL | — |
| EQUIPINDUSTRIA | VARCHAR2(1) | Equiparado a indústria | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | NFE | OPERACIONAL | — |
| CODPARCELAFRETEFOB | NUMBER(6,0) | Cód. parcela Frete FOB | OPERACIONAL | — |
| CODPARCELAOUTDESP | NUMBER(6,0) | Cód. Parcela Outras Desp.Fora NF | OPERACIONAL | — |
| CODPARCICMSANTECIP | NUMBER(6,0) | Contas a Pagar previsto. | OPERACIONAL | — |
| CODPARCELADIFALIQ | NUMBER(6,0) | Contas a Pagar previsto. | OPERACIONAL | — |
| CODCONTAINSSTOMADOR | NUMBER(10,0) | Campo para armazenar código da conta de despesa para o INSS tomador. | OPERACIONAL | — |
| PERCINSSTOMADOR | NUMBER(5,2) | Campo para armazenar o percentual de despesa para o INSS tomador | OPERACIONAL | — |
| RESSARCIMENTOSTNF | VARCHAR2(1) | Ressarcimento ST NF | OPERACIONAL | — |
| RESSARCIMENTOSTGUIA | VARCHAR2(1) | Ressarcimento ST Guia | OPERACIONAL | — |
| ADJUDICACAO | VARCHAR2(1) | Ressarcimento ST Guia | OPERACIONAL | — |
| CFOPRESSARCIMENTOSTGUIA | NUMBER(8,0) | CFOP Ressarcimento | OPERACIONAL | — |
| SITTRIBUTRESSARCIMENTOSTGUIA | VARCHAR2(3) | Sit. Tributária Ressarcimento | OPERACIONAL | — |
| USADRAWBACK | VARCHAR2(1) | Pedido em regime DrawBack Suspensão (importação) | OPERACIONAL | — |
| UTILIZAICMSDIFZERADO | VARCHAR2(1) | Utilizar ICMS diferido com alíquota zero (importação) | OPERACIONAL | — |
| CALCPISCOFINSBASERED | VARCHAR2(1) | Calcular PIS/COFINS sobre a base ICMS reduzida (importação) | OPERACIONAL | — |
| PERCSESTSENAT | NUMBER(5,2) | % SEST/SENAT | OPERACIONAL | — |
| CODCONTASESTSENAT | NUMBER(10,0) | Conta SEST/SENAT | OPERACIONAL | — |
| CONSFRETEFOBBASESTNF | VARCHAR2(1) | Indica se o frete FOB irá compor a base de calculo do ST NF. | OPERACIONAL | — |
| CODPARCELAFUNRURAL | NUMBER(6,0) | Cód. parcela FUNRURAL | OPERACIONAL | — |
| CONSCAPATAZIAICMS | VARCHAR2(1) | Considerar o valor da Capatazia para cálculo do ICMS Normal, ST, presumido e Antecipado na importação | OPERACIONAL | — |
| DEDUZIRSUFRAMAALIQEXT | VARCHAR2(1) | Deduzir Suframa Créd. ICMS Aliq. Ext. ST ¿ Caso esse parâmetro esteja "Sim", será desconsiderado a opção "Deduzir Suframa Crédito ICMS", para que o calculo seja somente na alíquota externa do ST. | OPERACIONAL | — |
| EMAILNFE | VARCHAR2(3500) | E-mail NF-e ¿ Ao acrescentar mais de um e-mail, estes deverão ser separados por ponto e vírgula (;) | OPERACIONAL | — |
| TRANSPCREDENCIADOSEFAZ | VARCHAR2(1) | Transportador Credenciado na SEFAZ ¿ Se Revenda-Transportador e com credenciamento na SEFAZ igual a "SIM", deve informar o Nº Credenciamento na SEFAZ para gerar em Inf Complementares da NF-e (Legislação de Goiás). Utilizar caso o campo "Revenda" = "Transportadora(T)" | OPERACIONAL | — |
| NUMCREDENCIAMENTOSEFAZ | VARCHAR2(30) | Nº do Credenciamento SEFAZ ¿ Número do Credenciamento na SEFAZ. Utilizar quando o campo "Transportador Credenciado na SEFAZ" = "Sim" | OPERACIONAL | — |
| CONSIPICALCICMSANT | VARCHAR2(1) | Considera IPI no calc. do ICMS Antecipado ¿ Se marcado como SIM, será considerado o valor do IPI no calculo do ICMS Antecipado. | OPERACIONAL | — |
| HORACOLETA | NUMBER(2,0) | Determina a hora da coleta da transportadora | OPERACIONAL | — |
| CREDITARSALDOESTVERBA | VARCHAR2(1) | 202/VERBA | OPERACIONAL | — |
| USAECOMMERCEUNILEVER | VARCHAR2(1) | Usa no E-commerce da Unilever ¿ Com essa opção marcada o registro será enviado para o E-Commerce da Unilever | OPERACIONAL | — |
| USADEBCREDOPERLOG | VARCHAR2(1) | Utilizar déb./créd. de conta corrente de Operador Logístico | OPERACIONAL | — |
| DIAPGVERBAOPERLOG | NUMBER(2,0) | Dia de Pagamento da Verba de Operador Logístico | OPERACIONAL | — |
| CONTRIBUINTEDOCPRB | VARCHAR2(1) | Indicativo se o fornecedor é contribuinte da contribuição previdenciária sobre a receita bruta (CPRB) | OPERACIONAL | — |
| CREDITADESCMENOROPERLOG | VARCHAR2(1) | Credita conta corrente de Operador Logístico com desconto menor que a referência | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da Sefaz | OPERACIONAL | — |
| URLBASERASTREIO | VARCHAR2(255) | URL base de rastreio totvs e-commerce | OPERACIONAL | — |
| DEDUZIRSUFRAMADIFALIQ | VARCHAR2(1) | Deduzir Suframa Diferença de Alíquotas | OPERACIONAL | — |
| CODLICITGRUPOFORNEC | NUMBER(3,0) | Grupo de Fornecedor Licitação | OPERACIONAL | — |
| FORMAPGTO | NUMBER | Forma de pagamento utilizada na geração do arquivo na rotina 770. | OPERACIONAL | — |
| ASSOCIACAODESPORTIVA | VARCHAR2(1) | Indica se o fornecedor tem vinculo com associação desportiva | OPERACIONAL | — |
| CODIGONACIONALOBRAS | VARCHAR2(14) | Código Nacional de Obras | OPERACIONAL | — |
| DETENTORREGESPECIAL | CHAR(1) | Detentor de Regime Especial | OPERACIONAL | — |
| DEDUZIRFCPICMSDOFCPST | VARCHAR2(1) | Deduzir o FCP ICMS do valor do FCP ST | OPERACIONAL | — |
| CONSIDERARPAUTAZEROSTGUIA | VARCHAR2(1) | Considerar pauta zero para cálculo do ST Guia | OPERACIONAL | — |
| CALCCREDICMSBASEREDUZIDA | VARCHAR2(1) | Utiliza crédito de ICMS sobre base reduzida | OPERACIONAL | — |
| CODCENTROCUSTO | VARCHAR2(40) | Código Centro de custo | OPERACIONAL | — |
| PERCMARGEMGARANTIDA | NUMBER(12,4) | Percentual de Margem Garantida | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código do fornecedor na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Indica a data que o fornecedor foi integrado com a SofitView | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | DATE | Indica a data que o fornecedor e foi inativado na SofitView | OPERACIONAL | — |
| GERARRECEITARESTITUICAO | VARCHAR2(1) | Gera receita na devolução de mercadoria somente do total dos produtos | OPERACIONAL | — |
| CONDCOMERCAUTORIZMED | VARCHAR2(20) | Condição Comercial do Canal Autorizador | OPERACIONAL | — |
| MANIFESTACAOAUTOMATICA | VARCHAR2(1) | Manifesta Notas Automaticamente | OPERACIONAL | — |
| GERAPEDIDOCOMPRAXML | VARCHAR2(1) | Gerar pedido de compra com XML | OPERACIONAL | — |
| USAREDICMSPARA | VARCHAR2(1) | Define se a redução da base de ICMS será do tipo PARA o % informado | OPERACIONAL | — |
| CONSDESONNOVESUFRAMA | VARCHAR2(1) | Considera ICMS desoneração motivo 9 calculo Suframa/Repasse | OPERACIONAL | — |
| GRAVARCODFAB253 | VARCHAR2(1) | Gravar código de fábrica na rotina 253 | OPERACIONAL | — |
| UTILIZAFATOR253 | VARCHAR2(1) | Utilizar fator de conversão da rotina 253 | OPERACIONAL | — |
| IMPORTAXMLAUTOMATICO | VARCHAR2(1) | Importa XML automático | OPERACIONAL | — |
| DEDUZIRIPIBASEDIFALIQ | VARCHAR2(1) | Deduzir IPI da base Diferencial Alíquota | OPERACIONAL | — |
| CONSFRETEFOBBASEDIFALIQ | VARCHAR2(1) | Considerar Frete Fob na base Diferencial Alíquota | OPERACIONAL | — |
| ALIMENTAFUNDOMULTIFILIAL | VARCHAR2(1) | Alimenta Fundo Multi-filial | OPERACIONAL | — |
| ORIGEMPARCFINANC | VARCHAR2(1) | Origem do parcelamento financeiro na Importação do XML | OPERACIONAL | — |
| APLICAVERBAREBCUSTO | VARCHAR2(1) | Aplica Rebaixa Custo 1301 - Multifilial | OPERACIONAL | — |
| TIPOFRETEDESPACHO | VARCHAR2(1) | Tipo de Frete Despacho | OPERACIONAL | — |
| TIPOVENCIMENTO | VARCHAR2(1) | Campo para armazenar o tipo de Vencimento (F- Faturamento, S - Data Embarque,  E- Data Entrega,  X- Data Fixa,  P- Emissão Pedido). | OPERACIONAL | — |
| APLICREBCUSTOMULTIFILIAL | VARCHAR2(1) | Aplica Rebaixa Custo 1301 - Multifilial | OPERACIONAL | — |
| FORMATRIBPRODRURAL | VARCHAR2(1) | Forma de tributação para Produtores Rurais ¿ Forma de tributação da contribuição previdenciária sobre a folha de pagamento ¿ para Produtores Rurais | OPERACIONAL | — |
| INDAQPRODRURAL | VARCHAR2(1) | Indicativo da aquisição da produção rural | OPERACIONAL | — |
| PRODUTORRURAL | VARCHAR2(1) | Produtor Rural ¿ Informa se o fornecedor é produtor rural | OPERACIONAL | — |
| CPFPRODUTORRURAL | VARCHAR2(18) | CPF referente ao produtor rural | OPERACIONAL | — |
| PERCCONTRIBPREVDESC | NUMBER(12,4) | Percentual do Valor Contribuição Prev. Desc. | OPERACIONAL | — |
| PERCCONTRIBBEMCONC | NUMBER(12,4) | Percentual do Valor Contribuição Bem. Concedido | OPERACIONAL | — |
| PERCCONTRIBSENAR | NUMBER(12,4) | Percentual do Valor Contribuição SENAR | OPERACIONAL | — |
| CODFORNECBAL | VARCHAR2(4) | Código do fornecedor que será enviado para a balança de retaguarda | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| UTILIZAPISCOFINSTRIBENT | VARCHAR2(1) | Carregar tributos PIS e COFINS da Rotina 212. | OPERACIONAL | — |
| UTILIZAICMSTRIBENT | VARCHAR2(1) | Carregar tributos ICMS da Rotina 212. | OPERACIONAL | — |
| JUROCAPITALPROP | VARCHAR2(1) | Juros de Capital Próprio | OPERACIONAL | — |
| LIBERAENTIMPXML | VARCHAR2(1) | Libera pré-entrada na importação xml automático | OPERACIONAL | — |
| DESCREDICMSFCP3010 | VARCHAR2(1) | Desconsiderar %Red ICMS para cálculo do FCP ICMS na importação 3010 | OPERACIONAL | — |
| CODTIPOCHAVEPIX | VARCHAR2(2) | Código do tipo de chave PIX | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(100) | Chave do PIX | OPERACIONAL | — |
| ORIGEMCUSTOCONTTRANSF | VARCHAR2(1) | Tipo do Calculo do Custo Contábil nas Transferencias TV10 TV9 | OPERACIONAL | — |
| DEDUZIRCAPATAZIABASEII | VARCHAR2(1) | DEDUZIR CAPATAZIA DA BASE II | OPERACIONAL | — |
| DEDUZIRCAPATAZIABASEPISCOFINS | VARCHAR2(1) | DEDUZIR CAPATAZIA BASE PIS/COFINS | OPERACIONAL | — |
| DEDUZIRICMSDIFBASEICMSATECIP | VARCHAR2(1) | Deduzir ICMS Diferido da Base do ICMS Antecipado | OPERACIONAL | — |
| ORGAOPUB | VARCHAR2(1) | Orgão Público | OPERACIONAL | — |
| TIPOORGAOPUB | VARCHAR2(2) | Define o tipo de órgão público ao qual o cliente pertence. | OPERACIONAL | — |
| PERCREDORGAOPUB | NUMBER(12,4) | Redução de órgão público para IBS, CBS e IS | OPERACIONAL | — |
| TIPOPESQUISAAUTOMATICA | VARCHAR2(1) | Tipo de pesquisa para importação automática de XML (Rotina 1321). | OPERACIONAL | — |
| SOMAICMSTV10 | VARCHAR2(1) | Somar o valor do ICMS no custo do produto na entrada TV10 | OPERACIONAL | — |
| ISUFEMIT | VARCHAR2(15) | Inscrição SUFRAMA do Emitente | OPERACIONAL | — |
| PERMITESPLITARPGTO | VARCHAR2(1) | Permite splitar pagamento para esse fornecedor | OPERACIONAL | — |
| CONSIDERACBSIBSBASEICMS | VARCHAR2(1) | Considerar CBS/IBS na base de cálculo do ICMS | OPERACIONAL | — |
| CONSIDERACBSIBSST2 | VARCHAR2(1) | Considerar CBS/IBS no crédito de ICMS para cálculo do ST | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
