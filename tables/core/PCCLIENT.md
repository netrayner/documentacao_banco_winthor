# 📊 Tabela: PCCLIENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código — Código do Cliente. | CHAVE PRIMÁRIA (PK) | — |
| CLIENTE | VARCHAR2(60) | Cliente — Nome do Cliente Pessoa Física ou Razão Social para Pessoa Jurídica. | OPERACIONAL | — |
| ENDERCOB | VARCHAR2(40) | Endereço Cobrança | OPERACIONAL | — |
| BAIRROCOB | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| TELCOB | VARCHAR2(13) | Telefone Cobrança | OPERACIONAL | — |
| MUNICCOB | VARCHAR2(15) | Município | OPERACIONAL | — |
| ESTCOB | VARCHAR2(2) | Estado | OPERACIONAL | — |
| CEPCOB | VARCHAR2(9) | CEP | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Endereço Comercial | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| TELENT | VARCHAR2(13) | Telefone Comercial | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Município | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Estado | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | CEP | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | CNPJ/CPF — Digitar o CNPJ para pessoa jurídica e CPF para pessoa Física. | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Insc. Est. / Produtor — Informar Inscrição Estadual. Caso não tenha, informar ISENTO. | OPERACIONAL | — |
| DTULTCOMP | DATE | Data da Última Compra | OPERACIONAL | — |
| CODATV1 | NUMBER(6,0) | Atividade | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Bloqueio | OPERACIONAL | — |
| CODUSUR1 | NUMBER(4,0) | RCA 1 — Código do RCA | OPERACIONAL | [PCUSUARI](PCUSUARI.md) (lógica) |
| CODUSUR2 | NUMBER(4,0) | RCA 2 — Código do RCA | OPERACIONAL | [PCUSUARI](PCUSUARI.md) (lógica) |
| FAXCLI | VARCHAR2(15) | Fax | OPERACIONAL | — |
| LIMCRED | NUMBER(12,2) | Limite de crédito | OPERACIONAL | — |
| OBS | VARCHAR2(40) | Observações — Observações gerais | OPERACIONAL | — |
| DTPRIMCOMPRA | DATE | Data primeira compra | OPERACIONAL | — |
| CODCLIPRINC | NUMBER(6,0) | Cliente Principal | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código cobrança | OPERACIONAL | [PCCOB](PCCOB.md) (lógica) |
| DTREGLIM | DATE | Sem descrição | OPERACIONAL | — |
| DTVENCLIMCRED | DATE | Data da vencimento limite de crédito | OPERACIONAL | — |
| DTBLOQ | DATE | Data de Bloqueio — Exibição de data que cliente foi bloqueado | OPERACIONAL | — |
| DTCADASTRO | DATE | Data e Hora de Cadastro | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Praça | OPERACIONAL | [PCPRACA](PCPRACA.md) (lógica) |
| FANTASIA | VARCHAR2(40) | Fantasia — Nome fantasia da empresa (Pessoa Jurídica). | OPERACIONAL | — |
| EMITEDUP | VARCHAR2(1) | Emite Duplicata Mercantil | OPERACIONAL | — |
| OBS2 | VARCHAR2(40) | Observação linha 2 | OPERACIONAL | — |
| VIP | VARCHAR2(1) | Classificação — Classificação ABC de Cliente Automática. A informação deste é preenchida na atualização da opção 5 da rotina 506. O calculo é regra fixa da rotina, documento: http://tdn.totvs.com/pages/releaseview.action?pageId=80970966 | OPERACIONAL | — |
| PONTOREFER | VARCHAR2(40) | Ponto de Referência | OPERACIONAL | — |
| HORARIORECEB | VARCHAR2(5) | Sem descrição | OPERACIONAL | — |
| PREDIOPROPRIO | VARCHAR2(1) | Prédio Próprio | OPERACIONAL | — |
| INICIOATIV | DATE | Data de Início das Atividades | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última Alteração | OPERACIONAL | — |
| TIPOULTALTER | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBSCREDITO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Tipo de Pessoa — Indica se o cliente é pessoa física ou jurídica. | OPERACIONAL | — |
| ISENTAJUROS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TELENT1 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | E-mail | OPERACIONAL | — |
| SENHA_WEB | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de Exclusão | OPERACIONAL | — |
| FREQVISITA | NUMBER(1,0) | Frequência de Visitas | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Plano de Pagamento | OPERACIONAL | [PCPLPAG](PCPLPAG.md) (lógica) |
| PRAZOADICIONAL | NUMBER(4,0) | Prazo adicional | OPERACIONAL | — |
| OBS3 | VARCHAR2(60) | Observação linha 3 | OPERACIONAL | — |
| OBS4 | VARCHAR2(60) | Observação linha 4 | OPERACIONAL | — |
| PERDESC | NUMBER(6,2) | % Desconto | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Número de Sequencia de Entrega — Sequência que será utilizada durante as entregas | OPERACIONAL | — |
| PLPAGNEG | VARCHAR2(1) | Acessar Plano de Pagamentos Negociados | OPERACIONAL | — |
| PAISENT | VARCHAR2(18) | Pais | OPERACIONAL | — |
| CAIXAPOSTAL | NUMBER(5,0) | Caixa Postal | OPERACIONAL | — |
| CEPCXPOSTAL | NUMBER(8,0) | CEP Caixa Postal | OPERACIONAL | — |
| REGJUNTACOMERCIAL | VARCHAR2(15) | Registro na Junta Comercial | OPERACIONAL | — |
| MICROEMPRESA | VARCHAR2(2) | Micro Empresa | OPERACIONAL | — |
| DDDINTERNACIONAL | NUMBER(3,0) | DDD Internacional | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe Venda — Classificação manual de clientes, podendo ser preenchido de A a Z para controles internos em relatórios criados pela rotina 800. | OPERACIONAL | — |
| CLASSEMC | VARCHAR2(1) | Classe de margem de contribuição | OPERACIONAL | — |
| ENDERCOM | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| BAIRROCOM | VARCHAR2(40) | Bairro | OPERACIONAL | — |
| MUNICCOM | VARCHAR2(15) | Município | OPERACIONAL | — |
| ESTCOM | VARCHAR2(2) | Estado | OPERACIONAL | — |
| CEPCOM | VARCHAR2(9) | CEP | OPERACIONAL | — |
| TELCOM | VARCHAR2(13) | Telefone | OPERACIONAL | — |
| FAXCOM | VARCHAR2(15) | Fax | OPERACIONAL | — |
| SULFRAMA | VARCHAR2(15) | Suframa — Número Suframa do Cliente | OPERACIONAL | — |
| CODBARRA | NUMBER(14,0) | Código de barras | OPERACIONAL | — |
| ICMSANTECIP | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CACEX | VARCHAR2(15) | CACEX | OPERACIONAL | — |
| OBSENTREGA1 | VARCHAR2(75) | Observações | OPERACIONAL | — |
| OBSENTREGA2 | VARCHAR2(75) | Observações | OPERACIONAL | — |
| OBSENTREGA3 | VARCHAR2(75) | Observações | OPERACIONAL | — |
| PERDESC2 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PERDESC3 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PERDESC4 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PERDESC5 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PERDESCFIN | NUMBER(4,2) | % Desconto Financeiro | OPERACIONAL | — |
| ISENTOICMS | VARCHAR2(1) | Isento de ICMS | OPERACIONAL | — |
| PERDESCISENTOICMS | NUMBER(4,2) | % Desconto ICMS | OPERACIONAL | — |
| CODNILSEN | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| IMENT | VARCHAR2(15) | Insc. Municipal | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial de Faturamento — Filial para emissão de NFs do cliente. | OPERACIONAL | [PCFILIAL](PCFILIAL.md) (lógica) |
| ISENTOTXBOLETO | VARCHAR2(1) | Isento de Taxa de Boleto | OPERACIONAL | — |
| NUMTRANSVENDADESC | NUMBER(12,0) | Número de transação da venda que utilizou o crédito | OPERACIONAL | — |
| CONDVENDA1 | VARCHAR2(1) | Tipo de venda 1 | OPERACIONAL | — |
| CONDVENDA2 | VARCHAR2(1) | Tipo de venda 2 | OPERACIONAL | — |
| CONDVENDA3 | VARCHAR2(1) | Tipo de venda 3 | OPERACIONAL | — |
| CONDVENDA4 | VARCHAR2(1) | Tipo de venda 4 | OPERACIONAL | — |
| CONDVENDA5 | VARCHAR2(1) | Tipo de venda 5 | OPERACIONAL | — |
| CONDVENDA6 | VARCHAR2(1) | Tipo de venda 6 | OPERACIONAL | — |
| DTCAPITALSOCIAL | DATE | Data do Capital Social | OPERACIONAL | — |
| CAPITALSOCIAL | NUMBER(14,2) | Valor do Capital Social | OPERACIONAL | — |
| NUMBANCO1 | NUMBER(3,0) | Banco nº | OPERACIONAL | — |
| NUMAGENCIA1 | NUMBER(6,0) | Agência nº | OPERACIONAL | — |
| NUMCCORRENTE1 | VARCHAR2(15) | Conta Corrente | OPERACIONAL | — |
| NUMBANCO2 | NUMBER(3,0) | Banco nº | OPERACIONAL | — |
| NUMAGENCIA2 | NUMBER(6,0) | Agência nº | OPERACIONAL | — |
| NUMCCORRENTE2 | VARCHAR2(15) | Conta Corrente | OPERACIONAL | — |
| DTULTVISITA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Funcionário que efetou o cadastro | OPERACIONAL | [PCEMPR](PCEMPR.md) (lógica) |
| EMPFIXA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LIMITEAUTORI | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PERCOMCLI | NUMBER(5,2) | % Comissão | OPERACIONAL | — |
| NUMSEQROTARCA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DIASEMANA | VARCHAR2(10) | Dia da semana | OPERACIONAL | — |
| PERBASEVEND | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| RG | VARCHAR2(20) | RG — Digitar o RG para cadastro de pessoa física. | OPERACIONAL | — |
| ORGAORG | VARCHAR2(10) | Orgão Emissor | OPERACIONAL | — |
| DESCPRODUTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Código do Empregado que Cadastrou | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Último Funcinário a alterar o cadastro | OPERACIONAL | [PCEMPR](PCEMPR.md) (lógica) |
| VLESTOQUE | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLMEDIACOMPRAMESFORNEC | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| OBS5 | VARCHAR2(60) | Observação 5 | OPERACIONAL | — |
| DTULTCONSULTASERASA | DATE | Data da Última Consulta ao Serasa | OPERACIONAL | — |
| DTULTCONSULTASCI | DATE | Data da Última Consulta ao SCI | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Consumidor Final | OPERACIONAL | — |
| CODCANAL | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CLASSECOMERCIAL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| EMITENTECH | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| EMITENTECH2 | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| VALORALUGUEL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| EMPRESA | VARCHAR2(40) | Empresa que Trabalha | OPERACIONAL | — |
| ENDEREMPR | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| MUNICEMPR | VARCHAR2(15) | Município | OPERACIONAL | — |
| ESTEMPR | VARCHAR2(2) | Estado | OPERACIONAL | — |
| TELEMPR | VARCHAR2(13) | Telefone | OPERACIONAL | — |
| CARGO | VARCHAR2(30) | Cargo | OPERACIONAL | — |
| DTADMISSAO | DATE | Data de Admissão | OPERACIONAL | — |
| RENDAMENSAL | NUMBER(14,2) | Valor da Renda Mensal | OPERACIONAL | — |
| NOMECONJUGE | VARCHAR2(40) | Nome do Cônjuge | OPERACIONAL | — |
| CPFCONJUGE | VARCHAR2(15) | CPF | OPERACIONAL | — |
| EMPRESACONJUGE | VARCHAR2(40) | Empresa que Trabalha | OPERACIONAL | — |
| ENDERCONJUGE | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| MUNICCONJUGE | VARCHAR2(15) | Município | OPERACIONAL | — |
| ESTCONJUGE | VARCHAR2(2) | Estado | OPERACIONAL | — |
| TELCONJUGE | VARCHAR2(13) | Telefone | OPERACIONAL | — |
| CARGOCONJUGE | VARCHAR2(30) | Cargo | OPERACIONAL | — |
| DTADMISSAOCONJUGE | DATE | Data de Admissão | OPERACIONAL | — |
| RENDAMENSALCONJUGE | NUMBER(14,2) | Valor da Renda Mensal | OPERACIONAL | — |
| VLOUTRASRENDAS | NUMBER(14,2) | Valor de Outras Rendas | OPERACIONAL | — |
| CLIENTEELETRO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GERENCIAMENTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CALCULAST | VARCHAR2(1) | Calcular ST | OPERACIONAL | — |
| DTULTCONTATOCOB | DATE | Dt ult contato cob | OPERACIONAL | — |
| CODFUNCULTCONTATOCOB | NUMBER(8,0) | Cod func ult contato cob | OPERACIONAL | — |
| DTPROXCONTATOCOB | DATE | Dt prox contato cob | OPERACIONAL | — |
| ACEITACHTERCEIROS | VARCHAR2(1) | Aceita Cheque de Terceiros? | OPERACIONAL | — |
| CLIENTEFONTEST | VARCHAR2(1) | Calcular ST Fonte — Este campo indica quando o cliente é tributado com st fonte (PCCLIENT.CLIENTEFONTEST). | OPERACIONAL | — |
| RATINGSCI | VARCHAR2(2) | Indica o rating atual.\|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| OBSTESOURARIA | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| OBSCALLCENTER | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| OBSRECEPCAO | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| LISTAPLPAG | VARCHAR2(20) | Lista de Plano de Pagamento (Polibrás) | OPERACIONAL | — |
| TELCELENT | VARCHAR2(13) | Celular | OPERACIONAL | — |
| NUMCONCESSAO | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| ULTCODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMREGIAOCLI | NUMBER(4,0) | Região do Cliente. — Número da Região do cliente. | OPERACIONAL | — |
| EANENTREGA | NUMBER(14,0) | Código EAN para entrega | OPERACIONAL | — |
| EANCOBRANCA | NUMBER(14,0) | Código EAN para cobrança | OPERACIONAL | — |
| QTCHECKOUT | NUMBER(8,0) | Qt. CheckOut | OPERACIONAL | — |
| FREQDIAVISITA | NUMBER(4,0) | Freq. Dia Próx. Visita | OPERACIONAL | — |
| SITE | VARCHAR2(80) | Site | OPERACIONAL | — |
| CONDVENDA7 | VARCHAR2(1) | Tipo de venda 7 | OPERACIONAL | — |
| CONDVENDA8 | VARCHAR2(1) | Tipo de venda 8 | OPERACIONAL | — |
| CONDVENDA9 | VARCHAR2(1) | Tipo de venda 9 | OPERACIONAL | — |
| CONDVENDA10 | VARCHAR2(1) | Tipo de venda 10 | OPERACIONAL | — |
| CONDVENDA11 | VARCHAR2(1) | Tipo de venda 11 | OPERACIONAL | — |
| CONDVENDA12 | VARCHAR2(1) | Tipo de venda 12 | OPERACIONAL | — |
| CONDVENDA13 | VARCHAR2(1) | Tipo de venda 13 | OPERACIONAL | — |
| CONDVENDA14 | VARCHAR2(1) | Tipo de venda 14 | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(5,2) | % Bonificação Dinheiro | OPERACIONAL | — |
| CODSUFRAMA | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODPLPAG2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| TIPOCUSTOTRANSF | VARCHAR2(1) | Tipo de Custo de Transferência de Venda (Rotina 316) | OPERACIONAL | — |
| PERACRESTRANSF | NUMBER(4,2) | % Acréscimo no Custo de Transferência | OPERACIONAL | — |
| ANALISECRED | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PLPAGNEG2 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTERCLIESP | NUMBER(8,0) | Funcionário da Última Alteração no Cliente Especial | OPERACIONAL | — |
| DTULTALTERCLIESP | DATE | Data da Última Alteração no Cliente Especial | OPERACIONAL | — |
| DESTACAFRETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCBASEVENDQT | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| CODFILIALESTOQUE | VARCHAR2(1) | Código Filial Estoque | OPERACIONAL | — |
| TIPOCONVERSAOTV4 | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| APLICADESCNF | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODBARRACOB | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| CODBARRAENT | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| USAVLMINVENDABK | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UTILIZAIESIMPLIFICADA | VARCHAR2(1) | Utiliza IE Simplificada | OPERACIONAL | — |
| PRAZOADICIONAL2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOADICIONAL3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOADICIONAL4 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOADICIONAL5 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOADICIONAL6 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOADICIONAL7 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTABERTCC1 | DATE | Data de Abertura | OPERACIONAL | — |
| DTABERTCC2 | DATE | Data de Abertura | OPERACIONAL | — |
| CONDVENDA20 | VARCHAR2(1) | Tipo de venda 20 | OPERACIONAL | — |
| CLIENTEMONITORADO | VARCHAR2(1) | Cliente Monitorado | OPERACIONAL | — |
| NUMALVARA | VARCHAR2(30) | Alvará Psicotrópicos / Número Alvará | OPERACIONAL | — |
| DTVENCALVARA | DATE | Alvará Psicotrópicos / Data de Vencimento do Alvará | OPERACIONAL | — |
| TIPOEMPRESA | VARCHAR2(4) | Tipo de Empresa — Indica o tipo da empresa. Se for do tipo MEI porém optante SN(Simples Nacional), deverá ser informado SN para cálculo de tributações e informar "SIM" no campo "Empresa MEI optante pelo no SN", para que seja gravado no XML como MEI. | OPERACIONAL | — |
| CGCENTREGA | VARCHAR2(18) | CNPJ/CPF — CNPJ da empresa ou CPF da pessoa responsável por receber a entrega. | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | RCA 3 — Código do RCA | OPERACIONAL | [PCUSUARI](PCUSUARI.md) (lógica) |
| PARAIBASIM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTENQUADRAMENTOMICROEMPRESA | DATE | Sem descrição | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | Alíquota de ICMS Interna. | OPERACIONAL | — |
| DTVENCSUFRAMA | DATE | Data de Vencimento Suframa | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Contribuinte | OPERACIONAL | — |
| ORIGEMPRECO | VARCHAR2(1) | Origem de Preço de Mercadorias Monitoradas e Monitoradas de Alto Custo | OPERACIONAL | — |
| ACEITAVENDAFRACAO | VARCHAR2(1) | Aceita Venda Fracionada — Esta opção permite restringir a um cliente a venda fracionada definida no cadastro do produto. | OPERACIONAL | — |
| CODPLPAGPADRAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| EMITEDAE | VARCHAR2(1) | Emite DAE | OPERACIONAL | — |
| CONDVENDA98 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONDVENDA99 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ISENTOIPI | VARCHAR2(1) | Isento de IPI | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Observações Adicionais — Observações Financeiras que serão utilizadas na rotina "PCSIS1203 - Extrato de Cliente" | OPERACIONAL | — |
| DTNASC | DATE | Data de Nascimento | OPERACIONAL | — |
| FILIACAOPAI | VARCHAR2(40) | Filiação Pai | OPERACIONAL | — |
| FILIACAOMAE | VARCHAR2(40) | Filiação Mãe | OPERACIONAL | — |
| SEXO | VARCHAR2(1) | Sexo | OPERACIONAL | — |
| DTNASCCONJ | DATE | Data de Nascimento | OPERACIONAL | — |
| FILIACAOPAICONJ | VARCHAR2(40) | Filiação (Pai) | OPERACIONAL | — |
| FILIACAOMAECONJ | VARCHAR2(40) | Filiação (Mãe) | OPERACIONAL | — |
| RGCONJ | VARCHAR2(20) | RG | OPERACIONAL | — |
| ORGAORGCONJ | VARCHAR2(4) | Órgão Emissor | OPERACIONAL | — |
| CODMUNICIPIO | NUMBER(10,0) | Código da Cidade IBGE — Código oficial da Cidade IBGE Informada na aba "Dados Cadastrais" | OPERACIONAL | — |
| INCLUINOARQSCI | VARCHAR2(1) | Arquivo DCI — Arquivo SCI | OPERACIONAL | — |
| OBSGERENCIAL1 | VARCHAR2(80) | Observações Gerenciais | OPERACIONAL | — |
| OBSGERENCIAL2 | VARCHAR2(80) | Observações Gerenciais | OPERACIONAL | — |
| OBSGERENCIAL3 | VARCHAR2(80) | Observações Gerenciais | OPERACIONAL | — |
| TIPOCLIMED | VARCHAR2(2) | Indicar tipo cliente, se é hospital, farmácia, etc. | OPERACIONAL | — |
| HORAPROXCONTATO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOPROXCONTATO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| EXPORTARDADOSIMS | VARCHAR2(1) | Exportar Dados IMS | OPERACIONAL | — |
| COMPLEMENTOENT | VARCHAR2(80) | Complemento | OPERACIONAL | — |
| RESSARCIMENTOST | VARCHAR2(1) | Ressarcimento ST — Esta opção permite imprimir dados para ressarcimento de substituição tributária na emissão de nota fiscal. (PCCLIENT.RESSARCIMENTOST) | OPERACIONAL | — |
| REPASSE | VARCHAR2(1) | Utiliza Repasse | OPERACIONAL | — |
| DTULTCONSULTASINTEGRA | DATE | Sem descrição | OPERACIONAL | — |
| MEDDTLIBTRIBUT | DATE | Sem descrição | OPERACIONAL | — |
| MEDCODFUNCLIBTRIBUT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| RATINGSCI1 | VARCHAR2(2) | Indica o rating anterior.\|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| RATINGSCI2 | VARCHAR2(2) | Indica o rating registro mês anterior.\|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| PRAZOVALIDADE | NUMBER(4,0) | Prazo de Validade | OPERACIONAL | — |
| DTULTCOMPNESTLE | DATE | Sem descrição | OPERACIONAL | — |
| DIRETORIOCLIENTE | VARCHAR2(100) | Diretório para Foto do Cliente: | OPERACIONAL | — |
| CODCLIPALM | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMALVARAFUNC | VARCHAR2(30) | Alvará Funcionamento / Número Alvará | OPERACIONAL | — |
| DTVENCALVARAFUNC | DATE | Alvará Funcionamento / Data de Vencimento do Alvará | OPERACIONAL | — |
| DTVENCPRAZOADICIONAL | DATE | Sem descrição | OPERACIONAL | — |
| CLIENTEDAN | VARCHAR2(1) | Cliente DAN | OPERACIONAL | — |
| IEST | VARCHAR2(15) | Insc. Est. Sub. Tributário | OPERACIONAL | — |
| NUMTARE | VARCHAR2(20) | Número TARE | OPERACIONAL | — |
| CODSTATUSCOB | NUMBER(4,0) | indica a situação da cobrança do título | OPERACIONAL | — |
| USACROSS | VARCHAR2(1) | USACROSS | OPERACIONAL | — |
| VALIDAMAXVENDAPF | VARCHAR2(1) | Valida Máxima Venda de Pessoa Física — Valida máximo venda para Pessoa Física, Isento e Consumidor Final. | OPERACIONAL | — |
| DIGAGENCIA2 | VARCHAR2(1) | Digito — Digito da Agência | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Código da condição de venda | OPERACIONAL | — |
| ROTEIROMASTERFOODS | VARCHAR2(20) | Roteiro MasterFoods | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Cidade IBGE — Código da cidade IBGE, onde ao ser preenchido, no momento da gravação do cadastro, será atualizado os campos: Cidade, Cód.Município IBGE, UF e País conforme cadastro de cidade rotina 577. | OPERACIONAL | [PCCIDADE](../outros/PCCIDADE.md) (lógica) |
| ORGAOPUB | VARCHAR2(1) | Tipo de Órgão Público / Estadual | OPERACIONAL | — |
| NUMSEQATU | NUMBER | Numseqatu | OPERACIONAL | — |
| UFRG | VARCHAR2(2) | UF — Estado de emissão | OPERACIONAL | — |
| PRAZOMAXVALIDADE | NUMBER(6,0) | Prazo de Validade minímo do lote / (em dias) | OPERACIONAL | — |
| VALIDARMULTIPLOVENDA | VARCHAR2(1) | Validar Multiplo de Venda | OPERACIONAL | — |
| CLIENTPROTESTO | VARCHAR2(1) | Cliente Passível de Protesto de Títulos — Valida máximo venda para Pessoa Física, Isento e Consumidor Final. | OPERACIONAL | — |
| RFC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Valor do IVA, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| IEPS | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| EDOENT | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| EDOCOB | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| EDOCOM | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| SIGLADEC | VARCHAR2(5) | SIGLSDEC | OPERACIONAL | — |
| CODFUNCLANCPOTENCIALLIMCRED | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLPOTENCIALLIMCRED | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DTLANCPOTENCIALLIMCRED | DATE | Sem descrição | OPERACIONAL | — |
| VALIDARCAMPANHABRINDE | VARCHAR2(1) | Validar Campanha de Brinde | OPERACIONAL | — |
| MOTIVOEXCLUSAO | VARCHAR2(40) | Motivo Exclusão — Motivo de exclusão do cliente | OPERACIONAL | — |
| USABKCNPJCODCLIPRINC | VARCHAR2(1) | Indica se em Boleta Laser (1504) ou Remessas (1501) deverá ser impresso/enviado o CNPJ do cliente principal ou do cliente da venda. | OPERACIONAL | — |
| DTDESBLOQUEIO | DATE | Indica a data em que o cliente foi desbloqueado manualmente, através da rotina 1203 - Extrato do Cliente. | OPERACIONAL | — |
| ACEITATROCANEGATIVA | VARCHAR2(1) | Indica se aceita pedido de troca com valor negativo. | OPERACIONAL | — |
| CLIENTE2 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| MUNICENT2 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| MUNICCOB2 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| MUNICCOM2 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| QTESTRELA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| GRUPORAMOATIVI | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTCLASSIFICAESTRELA | DATE | Sem descrição | OPERACIONAL | — |
| DTCLASSIFICAGRUPO | DATE | Sem descrição | OPERACIONAL | — |
| INSCESTADUAL | VARCHAR2(20) | Código da Inscrição Estadual. | OPERACIONAL | — |
| TIPODESCISENCAO | VARCHAR2(1) | Indica o tipo de isenção de ICMS, que pode ser: N (Não Usar)  C (Por Cliente) ou T (Por Tributação). \|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| SUPRIMIDO | VARCHAR2(1) | Suprimido | OPERACIONAL | — |
| CGEENTAUX | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| ENVIADADOSSERASA | VARCHAR2(1) | Indica se são enviados os dados do cliente para o Serasa, através da rotina 1279 - Geração de Arquivo SERASA. | OPERACIONAL | — |
| BLOQUEIOSEFAZ | VARCHAR2(1) | Campo de status de bloqueio na SEFAZ. | OPERACIONAL | — |
| DTVALIDASEFAZ | DATE | Campo de informação da data e hora de bloqueio ou desbloqueio na SEFAZ. | OPERACIONAL | — |
| USAIVAFONTEDIFERENCIADO | VARCHAR2(1) | Indica se o calculo do st fonte para clientes fonte st sera realizado com IVA diferenciado informado por cliente. | OPERACIONAL | — |
| IVAFONTE | NUMBER(8,4) | Iva diferenciado para calculo de st fonte. | OPERACIONAL | — |
| CODPRACACOB | NUMBER(6,0) | Código da praça de cobrança. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Indica o código da transportadora padrão. | OPERACIONAL | — |
| GEOTIPOPRECOST | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| GEOTIPOEMBALAGEM | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| ORGAOPUBFEDERAL | VARCHAR2(1) | Indica se o cliente é orgão public federal. | OPERACIONAL | — |
| CODHIST | NUMBER(6,0) | Código do histórico de bloqueio. | OPERACIONAL | — |
| CODCOBTV1 | VARCHAR2(4) | Código de cobrança boleto para venda normal. | OPERACIONAL | — |
| CODCOBTV3 | VARCHAR2(4) | Código de cobrança boleto para venda a faturar. | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | indica se para o cliente emite Nota fiscal (N), Cupom fiscal (C) ou Ambos (A). | OPERACIONAL | — |
| DTIMPORTINTEGRACAO | DATE | Data da última importação do registro na filial de destino da informação. | OPERACIONAL | — |
| ISENTODIFALIQUOTAS | VARCHAR2(1) | Isento de difereça de alíquotas. | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Frete do cliente CIF ou FOB. | OPERACIONAL | — |
| OBSSUFRAMA | VARCHAR2(80) | Observação cliente suframa. | OPERACIONAL | — |
| CODCNAE | VARCHAR2(60) | Indica o código nacional de atividade econômica. | CHAVE ESTRANGEIRA (FK) | [PCCNAE](../outros/PCCNAE.md) |
| VLFRETE | NUMBER(16,3) | Indica o valor de frete por cliente. | OPERACIONAL | — |
| VLMAXCOBFRETE | NUMBER(12,2) | Indica o valor máximo de pedido para cobrança de frete. | OPERACIONAL | — |
| CODREDE | NUMBER(4,0) | Indica o código da rede do cliente. | OPERACIONAL | — |
| TIPOCUSTOTRANSF_FILIAIS | VARCHAR2(1) | Indica o tipo de custo de transferência entre Filias. | OPERACIONAL | — |
| ATUALIZASALDOCCDESCFIN | VARCHAR2(1) | Indicar se o RCA vai receber débito\crédito no desconto financeiro. | OPERACIONAL | — |
| OBS_ADIC | CLOB | Indica a observação adicional. | OPERACIONAL | — |
| LIMCREDCPF | NUMBER(14,2) | Indica se utiliza limite de crédito por CNPJ/CPF. | OPERACIONAL | — |
| BLOQUEIODEFINITIVO | VARCHAR2(1) | Indica o bloqueio definitivo do cliente. | OPERACIONAL | — |
| NUMREGISTROIMUNE | VARCHAR2(20) | Número do registro do cliente. | OPERACIONAL | — |
| INVESTIMENTO | VARCHAR2(1) | Indica se cliente é de investimento. | OPERACIONAL | — |
| FOCO | VARCHAR2(1) | Indica se cliente é foco. | OPERACIONAL | — |
| FOTOGRAFIASUCESSO | VARCHAR2(1) | Indica se cliente é fotografia de sucesso. | OPERACIONAL | — |
| PDVINVESTIMENTO | VARCHAR2(1) | Indica se cliente tem PDV com investimento. | OPERACIONAL | — |
| CONTAGEMESTOQUE | VARCHAR2(1) | Indica se cliente deve ter estoque contado. | OPERACIONAL | — |
| PARTICIPAFUNCEP | VARCHAR2(1) | Indica se o cliente participa do FUNCEP. | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Indica o código do profissional. | OPERACIONAL | — |
| ATENDEDOMINGO | VARCHAR2(1) | Indica se o cliente e atendido no Domingo. | OPERACIONAL | — |
| ATENDESEGUNDA | VARCHAR2(1) | Indica se o cliente e atendido na Segunda. | OPERACIONAL | — |
| ATENDETERCA | VARCHAR2(1) | Indica se o cliente e atendido na Terça. | OPERACIONAL | — |
| ATENDEQUARTA | VARCHAR2(1) | Indica se o cliente e atendido na Quarta. | OPERACIONAL | — |
| ATENDEQUINTA | VARCHAR2(1) | Indica se o cliente e atendido na Quinta. | OPERACIONAL | — |
| ATENDESEXTA | VARCHAR2(1) | Indica se o cliente e atendido na Sexta. | OPERACIONAL | — |
| ATENDESABADO | VARCHAR2(1) | Indica se o cliente e atendido no Sábado. | OPERACIONAL | — |
| EMITEPVENDANFSEMDESC | VARCHAR2(1) | Indica se preço na nota fiscal sem desconto. | OPERACIONAL | — |
| CODCLIWEB | NUMBER(15,0) | Indica o código do cliente WEB. | OPERACIONAL | — |
| DTULTALTERSRVPRC | DATE | Indica a data da ultima alteração. | OPERACIONAL | — |
| USACRECLIFAT | VARCHAR2(1) | Indica se utiliza o crédito de cliente. | OPERACIONAL | — |
| PERCOMFILIALBROKER | NUMBER(8,4) | Indica o percentual de comissão a ser paga pela indústria para uma filial que seja Broker. | OPERACIONAL | — |
| PERFRETEBROKER | NUMBER(8,4) | Indica o percentual de frete pago pela indústria para uma filial que seja Broker. | OPERACIONAL | — |
| BLOQVENDAPF | VARCHAR2(1) | Indica se as vendas para pessoa física deverão ou não ser permitidas. | OPERACIONAL | — |
| AREALOJAM2 | NUMBER(8,0) | Indica a area loja M2. | OPERACIONAL | — |
| PERMITEALTERCOBRANCACR | VARCHAR2(1) | Indica se é permitido alterar a cobrança de títulos deste cliente (via rotina 1211). | OPERACIONAL | — |
| DTVALIDADECONV | DATE | Indica a data de validade para uso da cobrança CONV nas vendas. | OPERACIONAL | — |
| BLOQUEIODATACHEQ | VARCHAR2(1) | Indica se o cliete foi bloqueado pleo Datacheq. | OPERACIONAL | — |
| COMPLEMENTOCOM | VARCHAR2(80) | Indica o complemento comercial. | OPERACIONAL | — |
| NUMEROCOM | VARCHAR2(6) | Indica o número do endereço para comercial. | OPERACIONAL | — |
| COMPLEMENTOCOB | VARCHAR2(80) | Indica o complemento da cobrança. | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Indica o número do endereço para entrega. | OPERACIONAL | — |
| NUMEROCOB | VARCHAR2(6) | Indica o número do endereço para cobrança. | OPERACIONAL | — |
| STATUSCONSULTASINTEGRA | VARCHAR2(1) | Indica o status da consulta sintegra. | OPERACIONAL | — |
| DATACONSULTASINTEGRA | DATE | Indica a data da consulta sintegra. | OPERACIONAL | — |
| PERMINVALIDADE | NUMBER(7,4) | Percentual mínimo de validade compra. | OPERACIONAL | — |
| DATACOLETA | DATE | Data da última coleta de dados GPS realizada. | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Localização geografica. | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Localização geografica. | OPERACIONAL | — |
| SACADOELETRONICO | VARCHAR2(1) | Sacado eletrônico. | OPERACIONAL | — |
| PERCTOLVALIDADEPRODWMS | NUMBER(10,4) | Campo para armazenar percentual de tolerância para validade de produto, os valores possíveis são: de 0% a 100%. Campo utilizado apenas quando a filial utiliza WMS. | OPERACIONAL | — |
| ANVISA | VARCHAR2(1) | Medicamento controlado pela anvisa. | OPERACIONAL | — |
| SUS | VARCHAR2(1) | Sistema único de saude. | OPERACIONAL | — |
| TIPOCUSTOTRANSF_FILIALVIRTUAL | VARCHAR2(1) | Tipo do custo para transferência filial virtual. | OPERACIONAL | — |
| GERARCREDITODEVCLI | VARCHAR2(1) | Gerar Credito de Devolução. | OPERACIONAL | — |
| RETENCAOISS | VARCHAR2(1) | Cliente isento de ISS. | OPERACIONAL | — |
| HORACADASTRO | DATE | Hora do Cadastro. | OPERACIONAL | — |
| CODCLIINT | NUMBER(10,0) | Receber identificador do cliente. | OPERACIONAL | — |
| PRAZOMEDIOPLPAG | NUMBER(4,0) | Prazo médio máximo de pagamento. | OPERACIONAL | — |
| UTILIZAPRAZOMEDIOPLPAG | VARCHAR2(1) | Utiliza prazo médio máximo de pagamento. | OPERACIONAL | — |
| NUMALVARASUS | VARCHAR2(30) | Número alvará sus. | OPERACIONAL | — |
| DTVENCALVARASUS | DATE | Data vencimento alvará sus. | OPERACIONAL | — |
| OBSENTREGA4 | VARCHAR2(75) | Código de bairro de Cobrança. | OPERACIONAL | — |
| IMPORTADOCRM | VARCHAR2(1) | Cliente que foi importado do CRM.. | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Informar se o cliente é optante do simples. | OPERACIONAL | — |
| BLOQUEIOSEFAZPED | VARCHAR2(1) | Campo para Indentificar Clientes com Pedidos Bloqueados. | OPERACIONAL | — |
| ZONA | NUMBER(4,0) | Número da zona de visita do cliente | OPERACIONAL | — |
| CODBAIRROENT | NUMBER(6,0) | Código do bairro Comercial. | OPERACIONAL | — |
| CODBAIRROCOM | NUMBER(6,0) | Código de bairro de Entrega. | OPERACIONAL | — |
| CODBAIRROCOB | NUMBER(6,0) | Código de bairro de Cobrança. | OPERACIONAL | — |
| NUMCARTAOFIDELIDADE | VARCHAR2(20) | Número cartão fidelidade. | OPERACIONAL | — |
| CNPJCISP | VARCHAR2(8) | CNPJ para CISP. | OPERACIONAL | — |
| PISCOFINSCUMULATIVO | VARCHAR2(1) | PIS/COFINS Cumulativo | OPERACIONAL | — |
| ENVIONFEEMAILCOM | VARCHAR2(1) | Envio e-mail comercial | OPERACIONAL | — |
| VLMINIMOST | NUMBER(18,6) | Valor Mínimo para gerar contas a receber da ST | OPERACIONAL | — |
| TIPOTRATAMENTODESCFIN | VARCHAR2(2) | Tratamento desconto financeiro | OPERACIONAL | — |
| QTDDIASAPLICDESCFIN | NUMBER(4,0) | Qtde de dias | OPERACIONAL | — |
| ACEITASIMILAR | VARCHAR2(1) | Aceita o envio de produtos similares | OPERACIONAL | — |
| DTVENCALVARAANVISA | DATE | Dt. venc. Alvará anvisa | OPERACIONAL | — |
| DTVENCCRF | DATE | Dt. Venc CRF | OPERACIONAL | — |
| NUMALVARAANVISA | VARCHAR2(20) | Num. Alvará anvisa | OPERACIONAL | — |
| NUMCRF | VARCHAR2(20) | Num. CRF | OPERACIONAL | — |
| GERATITULOST | VARCHAR2(1) | Gerar contas à receber sep. para ST | OPERACIONAL | — |
| PRAZOVENCST | NUMBER(3,0) | Prazo venc. de contas à receber de ST | OPERACIONAL | — |
| AGREGARVALORSTDESCFIN | VARCHAR2(1) | Desconto financeiro sem st | OPERACIONAL | — |
| ENVIOPDFNFE | VARCHAR2(1) | Não enviar DANFE em PDF . | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código Pais | OPERACIONAL | — |
| USADESCFINSEPARADODESCCOM | VARCHAR2(1) | Usa deconto financeiro separado do desconto comercial | OPERACIONAL | — |
| UTILIZAPEDCLINFE | VARCHAR2(1) | Utiliza Pedido de Cliente NFE | OPERACIONAL | — |
| CODCONTAB | VARCHAR2(12) | Indica o código da conta contábil para o cliente. | OPERACIONAL | — |
| DIRETORIOCONTRATO | VARCHAR2(100) | Caminho do diretório do contrato | OPERACIONAL | — |
| DTINIVISTORIA | DATE | Data de inicio das vistorias de comodato | OPERACIONAL | — |
| PERIODVISTORIA | NUMBER(9,0) | Periodicidade das vistorias de comodato | OPERACIONAL | — |
| DTPROXVISTORIA | DATE | Data da próxima vistoria de comodato | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Este campo determina o plano de pagamento a ser utilizado para itens tipo medicamentos eticos do pedido | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Este campo determina o plano de pagamento a ser utilizado para itens tipo medicamentos genericos do pedido | OPERACIONAL | — |
| UTILIZAPLPAGMEDICAMENTO | VARCHAR2(1) | Flag que indica se vai ou não utilizar plano de pagamento para medicamento | OPERACIONAL | — |
| PRECOUTILIZADONFE | VARCHAR2(2) | Preço Utilizado na NF-e | OPERACIONAL | — |
| NUMCRM | VARCHAR2(10) | Número do Conselho Regional de Medicina | OPERACIONAL | — |
| NUMALVARARETINOICO | VARCHAR2(30) | Alvará Retinóico / Numero alvará | OPERACIONAL | — |
| DTVENCALVARARETINOICO | DATE | Alvará Retinóico / Data de Vencimento | OPERACIONAL | — |
| USAVENDAEXPORTACAO | VARCHAR2(1) | Habilita venda para exportação | OPERACIONAL | — |
| BLOQREMCOB | VARCHAR2(1) | Bloquear geração de arquivo remessa para o cliente. — Bloquear geração do arquivo de remessa para o cliente. Nas rotinas 1501, 1505 e 1510. Caso selecionado o sistema não envia o boleto para o banco. | OPERACIONAL | — |
| CLIATACADO | VARCHAR2(1) | Cliente Atacado — Utilizado como gatilho do preço de atacado pela rotina PCAUX2075. Quando cliente marcado como "SIM", os produtos registrados na venda utilizarão diretamento o preço de atacado, independente da quantidade vendida ou minima cadastrada para o produto. | OPERACIONAL | — |
| SENHACONVECF | NVARCHAR2(50) | Senha para clientes convênio do varejo | OPERACIONAL | — |
| ISENCAOSUFRAMA | VARCHAR2(1) | Isenção Suframa | OPERACIONAL | — |
| REGISTROIBAMA | VARCHAR2(30) | Nr Registro IBAMA | OPERACIONAL | — |
| DTVALIDADEIBAMA | DATE | Data validade IBAMA | OPERACIONAL | — |
| USADESCONTOICMS | VARCHAR2(1) | Desconto ICMS | OPERACIONAL | — |
| CODGLN | NUMBER(13,0) | Código GLN | OPERACIONAL | — |
| TIPOATIVCLI | VARCHAR2(1) | Este campo é referente ao ramo de atividade do CNAE | OPERACIONAL | — |
| CODPLPAGAGRUPAUTOMATIC | NUMBER(4,0) | Código Plano Pagamento Padrão para Agrupamento Agendado | OPERACIONAL | — |
| PERIODICIDADEAGRUP | NUMBER(4,0) | Periodicidade do Agrupamento Agendado | OPERACIONAL | — |
| DTULTAGRUPAMENTO | DATE | Data do Último Agrupamento Agendado | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(1) | Define o tipo de venda "Varejo" "Atacado" | OPERACIONAL | — |
| TAXABOLETONF | VARCHAR2(1) | Cobrar taxa de boleto pelo método de agrup.títulos no financ. | OPERACIONAL | — |
| TURNOENTREGA | VARCHAR2(5) | Define o turno de entrega do pedido do cliente | OPERACIONAL | — |
| NOMEFARMACEUTICO | VARCHAR2(40) | Campo que define o nome do farmacêutico | OPERACIONAL | — |
| NUMALVARAESPEC | VARCHAR2(30) | Campo que define o número do Alvará Especial | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| PERDESMAXPONDERADO | NUMBER(18,6) | Percentual de desconto ponderado do cliente. | OPERACIONAL | — |
| EMPRESACONVENIADA | VARCHAR2(1) | Empresa Conveniada. | OPERACIONAL | — |
| DIAFECHACONVENIO | NUMBER(2,0) | Dia de fechamento do convênio. | OPERACIONAL | — |
| QTDIASCARENCIACONV | NUMBER(2,0) | Carência do convênio. | OPERACIONAL | — |
| DTPROXDESDAGENDADO | DATE | Data do Proximo Desdobramento Agendado. | OPERACIONAL | — |
| APLICREDBASEICMSTRANSP | VARCHAR2(1) | Aplica Redução na Base ICMS de Transporte | OPERACIONAL | — |
| UTILIZACALCULOSTMT | VARCHAR2(1) | Usa novo cálculo de ST para MT | OPERACIONAL | — |
| TPCOMUNICADOSERASA | VARCHAR2(1) | Indicativo do Tipo de Comunicado ao Devedor. | OPERACIONAL | — |
| SERASAGERENCIE | VARCHAR2(1) | Definir se o cliente esta incluso no sistema Gerencie SERASA. | OPERACIONAL | — |
| DTSERASAGERENCIE | DATE | Definir a data de inclusão do cliente no sistema gerencie Serasa. | OPERACIONAL | — |
| PRAZOSERASAGERENCIE | NUMBER(3,0) | O prazo de monitoramento feito pelo sistema gerencie Serasa. | OPERACIONAL | — |
| DESCONSVALIDASEFAZ | VARCHAR2(1) | Desconsiderar Validações do cliente junto a sefaz. | OPERACIONAL | — |
| USADEBCREDRCA | VARCHAR2(1) | Usa débito e crédito de RCA no momento da venda. | OPERACIONAL | — |
| ORGAOPUBMUNICIPAL | VARCHAR2(1) | Define se o cliente é orgão público múnicipal em atendimento a  Lei Federal nº 9.718. | OPERACIONAL | — |
| CODBAIRRODELIV | NUMBER(6,0) | Rota de entrega para cliente. | OPERACIONAL | — |
| CODCIDADECOM | NUMBER(6,0) | Cidade IBGE | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Cód. Promoção Med. Padrão | OPERACIONAL | — |
| DTULTALTER1203 | DATE | Data da ultima alteração da 1203 | OPERACIONAL | — |
| CODFUNCULTALTER1203 | NUMBER(8,0) | Código do funcionario que realizou a ultima alteração na 1203 | OPERACIONAL | — |
| CLICRM | VARCHAR2(1) | Cliente no processo de CRM — Define que o cliente esta no processo de CRM | OPERACIONAL | — |
| RECEBERBOLETOPOREMAIL | VARCHAR2(1) | BOLETO, EMAIL | OPERACIONAL | — |
| DIAFATURAR | NUMBER(2,0) | Dia do mês para iniciar faturamento. | OPERACIONAL | — |
| NILPLPAGSOBREPOEPLPAGDISTRIB | VARCHAR2(1) | Plano de pagamento do cliente sobrepõe Plano pagamento da distribuição | OPERACIONAL | — |
| PARTICIPAFARMACIAPOPULAR | VARCHAR2(1) | Participa Farmácia Popular | OPERACIONAL | — |
| TV10USACUSTOPRODUTO | VARCHAR2(1) | Utilizar custo p/ TV10 do cadastro do produto | OPERACIONAL | — |
| USASEGURO | VARCHAR2(1) | Define se o cliente usa seguro ou não | OPERACIONAL | — |
| TIPOSEGURO | VARCHAR2(1) | Define o tipo de seguro Valor(V) ou Percentual(P) | OPERACIONAL | — |
| USAREGIMEESPISENSTFONTE | VARCHAR2(1) | Possui Regime Especial Isenção ST Fonte | OPERACIONAL | — |
| EMAILCOB | VARCHAR2(100) | E-mail utilizado para cobranças | OPERACIONAL | — |
| NOTIFICACAOTGI | VARCHAR2(2) | Tipo notificação do cliente com a integração TGI | OPERACIONAL | — |
| VALPESOVARMAPAWMS | CHAR(1) | Validar peso variável mapa WMS — Ao emitir o mapa de separação do WMS (1752) será alterado o pedido caso o peso do estoque seja diferente do pedido. | OPERACIONAL | — |
| PERMITEAGRUPAMENTO | VARCHAR2(1) | Permitir agrupamento de pedidos — Define se este cliente permite que seus pedidos sejam agrupados. | OPERACIONAL | — |
| BLOQUEIOINATIVIDADE | VARCHAR2(1) | Bloquear Cliente por Inatividade — Bloquear Cliente por Inatividade. Considerando a data da última compra com relação ao parâmetro na 132 (1402 - Bloquear automaticamente clientes inativos a mais de X dias). | OPERACIONAL | — |
| UTILIZATXDIFENTREGA | VARCHAR2(1) | Utiliza Taxa de Dificuldade de Entrega — Indica se para o cliente, será aplicado a taxa de dificuldade de entrega | OPERACIONAL | — |
| ISENTOTXENTREGA | VARCHAR2(1) | Isento da Taxa de Entrega — Indica se o cliente é isento da taxa de entrega | OPERACIONAL | — |
| CODFUNCANALISECRED | NUMBER(8,0) | Matricula do funcionário que solicitou a análise do crédito | OPERACIONAL | — |
| RIOLOG | VARCHAR2(1) | Cliente Participa do RIOLOG — Define se o cliente é participante do Rio Log. | OPERACIONAL | — |
| VENDALOCESTRANG | VARCHAR2(1) | Venda Local para Estrangeiro — Campo para definir se haverá vendas locais para cliente estrangeiro | OPERACIONAL | — |
| IDENTIFICESTRANG | VARCHAR2(20) | Campo para cadastro da Documentação de cliente, caso o mesmo seja Estrangeiro | OPERACIONAL | — |
| ACIONAMENTOCLIENTE | NVARCHAR2(4) | Este campo determina o plano de pagamento a ser utilizado para itens tipo medicamentos eticos do pedido | OPERACIONAL | — |
| DTALTDADOSBANCARIOS | DATE | Sem descrição | OPERACIONAL | — |
| DTULTALTERCLASSE | DATE | Sem descrição | OPERACIONAL | — |
| MELDTABERTCC1 | DATE | Sem descrição | OPERACIONAL | — |
| MELDTABERTCC2 | DATE | Sem descrição | OPERACIONAL | — |
| MELDTABERTCC3 | DATE | Sem descrição | OPERACIONAL | — |
| VALIDARLIMBONIFIC | VARCHAR2(1) | Validar Limite de Bonificação — Define se o cliente irá validar o percentual de limite de bonificação manual (TV5) amarrado a um TV1. | OPERACIONAL | — |
| TIPOCUSTOMANIF | VARCHAR2(2) | Define o tipo de preço que será utilizado para os iens na venda manifesto | OPERACIONAL | — |
| DIALIMITFATU | NUMBER(2,0) | Dia Limite para Faturar | OPERACIONAL | — |
| FORCECLIPF | VARCHAR2(1) | Forçar Pessoa Física — Forçar cadastro do cliente como pessoa física. Independente de ser contribuinte ou não. | OPERACIONAL | — |
| FORCACLIPJ | VARCHAR2(1) | Forçar Pessoa Jurídica — Forçar cadastro do cliente como pessoa jurídica. Independente de ser contribuinte ou não. | OPERACIONAL | — |
| EMAILNFE | VARCHAR2(3500) | E-mail para nota fiscal eletronica. | OPERACIONAL | — |
| EMAILNFE_AUX | VARCHAR2(3500) | Sem descrição | OPERACIONAL | — |
| SALDOLIMCREDBROKER | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLLIMCREDBROKER | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERMITIRAGRUPARTITULO | VARCHAR2(1) | Permitir agurpar titulos do cliente. | OPERACIONAL | — |
| CODCNES | VARCHAR2(10) | Cadastro Nacional de Estabelicimentos de Saúde — Indica o código do CNES(Cadastro Nacional de Estabelecimentos de Saúde) | OPERACIONAL | — |
| NUMDIASPROTESTO | NUMBER(2,0) | Campo utilizado para informar a quantidade de dias de protesto na geração da remessa. | OPERACIONAL | — |
| TIPODIAUTILROTA | VARCHAR2(1) | Tipo dia útil para geração da rota | OPERACIONAL | — |
| LIMITECREDSUPPLI | NUMBER(12,2) | Limite de credito suppliercard | OPERACIONAL | — |
| USACMVDIFERENCIADO | VARCHAR2(1) | Utiliza CMV Diferenciado — Caso esteja como Sim(S), no momento da venda, será utilizado o % de CMV Diferenciado da rotina 514 | OPERACIONAL | — |
| SITUACAOECOMMERCEUNILEVER | VARCHAR2(3) | Situação no e-commerce Unilever — Informa se o cliente esta apto ou não a comprar no e-commerce da Unilever | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se o cliente faz pagamento usando cheque moradia | OPERACIONAL | — |
| USATDE | VARCHAR2(1) | Usa TDE no cálculo do Frete | OPERACIONAL | — |
| CODROTAINSERVIVEL | NUMBER(6,0) | Rota de entrega inservível | OPERACIONAL | — |
| PRAZOENTREGACARCACA | NUMBER(3,0) | Prazo para devolução de Carcaça (dias) | OPERACIONAL | — |
| CODUSURECOMMERCE | NUMBER(4,0) | RCA e-commerce Unilever | OPERACIONAL | — |
| CRF | VARCHAR2(30) | CRF suppliercard - Parametrização de faturamento. | OPERACIONAL | — |
| QTDIASVENCLIMCRED | NUMBER(4,0) | Qtd dias vencto limite crédito | OPERACIONAL | — |
| COZINHAINDUSTRIAL | VARCHAR2(1) | Define se o cliente é cozinha industrial | OPERACIONAL | — |
| CRF_AUX | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| AUX_QTDIASVENCLIMCRED | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PROXNUMSEQEND | NUMBER(8,0) | Próximo código sequencial de identificação de endereço | OPERACIONAL | — |
| DTSYNCPATHFIND | DATE | Indica a Data de Sincronização com o Path Find | OPERACIONAL | — |
| ACEITAPEDMONTPATHFIND | VARCHAR2(1) | Indica se o cliente aceita enviar pedido montado para a integração para o Path Find | OPERACIONAL | — |
| ACEITAINSERIRPRODUTOAUT | VARCHAR2(1) | Permite Inserir Item no Pedido de Forma Automática | OPERACIONAL | — |
| TV1OBRIGATORIOTV5 | VARCHAR2(1) | Define se é obrigatório informar um TV para pedidos TV5 | OPERACIONAL | — |
| DIGAGENCIA1 | VARCHAR2(2) | Dígito — Dígito da Agência | OPERACIONAL | — |
| DIGAGENCIA1_AUX | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| TIPODOCUMENTOENTREGAFUTURA | VARCHAR2(1) | Tipo de documento para entrega futura | OPERACIONAL | — |
| INCIDENCIACPRB | VARCHAR2(1) | Incidencia de CPRB | OPERACIONAL | — |
| PERCREDICMS | NUMBER(18,6) | Indica o percentual de redução da base de ICMS | OPERACIONAL | — |
| MOTIVOBLOQ | CLOB | Motivo detalhado do bloqueio do cliente. | OPERACIONAL | — |
| PERCFRETEAUTON | NUMBER(6,2) | Frete Autônomo | OPERACIONAL | — |
| CODCLASSE_DMS | VARCHAR2(30) | Código da classe de viabilidade DMS - Unilever | OPERACIONAL | — |
| CLIEXCLUSIVO_DMS | VARCHAR2(5) | liente Exclusivo DMS - Unilever | OPERACIONAL | — |
| CODGRUPO_DMS | VARCHAR2(40) | Código do grupo economico DMS - Unilever | OPERACIONAL | — |
| CODCANAL_DMS | VARCHAR2(50) | Código do canal DMS - Unilever | OPERACIONAL | — |
| CODSEGMENTACAO_DMS | VARCHAR2(50) | Código de segmentação DMS - Unilever | OPERACIONAL | — |
| CODTIPONEGOCIO_DMS | VARCHAR2(50) | Código do tipo de negocio DMS - Unilever | OPERACIONAL | — |
| ENVIARCADINTEGRA_DMS | VARCHAR2(1) | Enviar cadastro para integração DMS - Unilever | OPERACIONAL | — |
| CODHOLDIN_DMS | VARCHAR2(20) | Código de holdin DMS - Unilever | OPERACIONAL | — |
| CODBANDEIRA_DMS | VARCHAR2(20) | Código de bandeira DMS - Unilever | OPERACIONAL | — |
| FREQVISITA_DMS | VARCHAR2(10) | Frequencia de visita DMS - Unilever | OPERACIONAL | — |
| CODTIPOVENDA_DMS | VARCHAR2(20) | Código Do tipo de venda DMS - Unilever | OPERACIONAL | — |
| CLIMEIOPTANTESN | VARCHAR2(1) | Indica se o cliente MEI é optante do simples nacional. | OPERACIONAL | — |
| POSSUIBENFFISCAL | VARCHAR2(1) | Possui BenefÍcio Fiscal | OPERACIONAL | — |
| USAREGIMEESPISENREDICMS | VARCHAR2(1) | Possui Regime Especial Isenção Redução ICMS | OPERACIONAL | — |
| CHECKINAPP | DATE | Data do check in no APP | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código do cliente na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Indica a data que o cliente foi integrado com a SofitView | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | DATE | Indica a data que o cliente foi inativado na SofitView | OPERACIONAL | — |
| RAZAORECEBEDORENDENT | VARCHAR2(60) | Razão Social | OPERACIONAL | — |
| CEPRECEBEDORENDENT | NUMBER(8,0) | CEP Recebedor | OPERACIONAL | — |
| IERECEBEDORENDENT | NUMBER(14,0) | IE Recebedor | OPERACIONAL | — |
| FONERECEBEDORENDENT | NUMBER(14,0) | Telefone Recebedor | OPERACIONAL | — |
| CODPAISRECEBEDORENDENT | NUMBER(6,0) | Codigo Pais | OPERACIONAL | — |
| EMAILRECEBEDORENDENT | VARCHAR2(60) | E-mail | OPERACIONAL | — |
| QTDIASAVENCERPRODUTO | NUMBER(4,0) | Dias vencimento do produto | OPERACIONAL | — |
| CODCONDCOMERCIAL | VARCHAR2(20) | Código da Condição Comercial (Indústria) | OPERACIONAL | — |
| CODGRUPOCOMERCIALMED | NUMBER(4,0) | Codigo do grupo comercial | OPERACIONAL | — |
| CODCAMINHOENTREGAMED | NUMBER(4,0) | Codigo do caminho de entrega | OPERACIONAL | — |
| CODMOTIVO_DMS | VARCHAR2(3) | Código de Motivo de encerramento - DMS Unilever | OPERACIONAL | — |
| CODROTINAALT | VARCHAR2(40) | Código da rotina que alterou o registro | OPERACIONAL | — |
| AGREGARIPIBASEICMS | VARCHAR2(1) | Agregar Valor de IPI na Base de ICMS | OPERACIONAL | — |
| CLIENTEMAISNEGOCIOS | VARCHAR2(1) | Cliente Mais Negócios | OPERACIONAL | — |
| DATAHORACONSULTAMAISNEGOCIOS | DATE | Data consulta no Mais Negócio | OPERACIONAL | — |
| PERMITEFATURARAPRAZOMAISNEG | VARCHAR2(1) | Permite Venda a Prazo Mais Negócios | OPERACIONAL | — |
| LIMITELIBERADOMAISNEG | NUMBER(22,6) | Limite Liberado Venda Mais Negócios | OPERACIONAL | — |
| STATUSMAISNEG | VARCHAR2(1) | Status Mais Negócios | OPERACIONAL | — |
| RETECAOIRORGPUB | VARCHAR2(1) | Retenção Imp. Renda ref. desc. fin. Bx.Cr. para Órg.Público | OPERACIONAL | — |
| RETECAOCSORGPUB | VARCHAR2(1) | Retenção Cont. Social ref. desc. fin. Bx.Cr. para Órg.Público | OPERACIONAL | — |
| RETECAOPISORGPUB | VARCHAR2(1) | Retenção PIS ref. desc. fin. Bx.Cr. para Órg.Público | OPERACIONAL | — |
| RETECAOCOFINSORGPUB | VARCHAR2(1) | Retenção COFINS ref. desc. fin. Bx.Cr. para Órg.Público | OPERACIONAL | — |
| RETECAOICMSSTORGPUB | VARCHAR2(1) | Retenção ICMS Retido(ST) ref. desc. fin. Bx.Cr. para Órg.Público | OPERACIONAL | — |
| RETECAOOUTDEDORGPUB | VARCHAR2(1) | Retenção Outras Deduções ref. desc. fin. Bx.Cr. para Órg.Público | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| FAIXASORTIMENTO | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| GERAGRPRETTRIB | VARCHAR2(1) | Gerar Grupo Retenções de Tributos  no XML | OPERACIONAL | — |
| CODGRUPOCLICOMISSMED | NUMBER(6,0) | Código Grupo Cliente Comissão | OPERACIONAL | — |
| TIPOCUSTOTRANSFTV9 | VARCHAR2(2) | Tipo de Custo de Transferência para Vendas TV9 | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data Alteracao | OPERACIONAL | — |
| CODTIPOCHAVEPIX | VARCHAR2(2) | Armazenar o código do tipo da chave PIX | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(100) | Armazenar chave PIX | OPERACIONAL | — |
| CAIXARETORNAVELWMS | VARCHAR2(1) | Informar se o cliente utilizará caixas retornáveis no wms. | OPERACIONAL | — |
| TIPOORGAOPUB | VARCHAR2(2) | Define o tipo de órgão público ao qual o cliente pertence. | OPERACIONAL | — |
| PERCREDORGAOPUB | NUMBER(12,4) | Redução de órgão público para IBS, CBS e IS | OPERACIONAL | — |
| RATEARSTPARCELAS | VARCHAR2(1) | Habilita rateio de ST e impostos em parcelas específicas (S/N) | OPERACIONAL | — |
| QTDEPARCIMPOSTOS | NUMBER(2,0) | Quantidade de parcelas para rateio de impostos | OPERACIONAL | — |
| PRAZOVENDA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| OCULTAREMAILXMLNFE | VARCHAR2(1) | Ocultar email do destinatário, no xml da NFe | OPERACIONAL | — |
| IERECEBEDORENDENT_BKP | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Relacionamentos comuns:**
  - Cidade/Município: `LEFT JOIN PCCIDADE I ON C.CODCIDADE = I.CODCIDADE`
  - Vendedores vinculados: `CODUSUR1` (principal) e `CODUSUR2` referenciam `PCUSUARI.CODUSUR`.
- **CNPJ/CPF (`CGCENT`):** pode conter pontuação; para normalizar em 14 dígitos use `LPAD(TRIM(REGEXP_REPLACE(C.CGCENT, '[^0-9]', '')), 14, '0')`.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
