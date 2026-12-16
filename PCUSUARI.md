# 📊 Tabela: PCUSUARI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| SENHA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| TIPOVEND | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PERCENT | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| PERCENT2 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CIDADE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CEP | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| TELEFONE1 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| TELEFONE2 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| CPF | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CI | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| FAX | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| BIP | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| MENS1 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| MENS2 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| MENS3 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| MENS4 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTINICIO | DATE | Sem descrição | OPERACIONAL | — |
| DTTERMINO | DATE | Sem descrição | OPERACIONAL | — |
| MOTIVO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTNASC | DATE | Sem descrição | OPERACIONAL | — |
| FIRMA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CGC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(25) | Bairro do cadastro de usuário | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CONJUGE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTNASCONJUGE | DATE | Sem descrição | OPERACIONAL | — |
| TIPOFIRMA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMDEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| DTULTVENDA | DATE | Sem descrição | OPERACIONAL | — |
| DTENTREGADOC | DATE | Sem descrição | OPERACIONAL | — |
| CODCOMOCLIENTE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CCORRENTE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| DTINFORMATIZA | DATE | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PROXNUMPED | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| ULTNUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMBANCO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMDVAGENCIA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCCORRENTE | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| NUMDVCCORRENTE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTULTALTERACAO | DATE | Sem descrição | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| VENDEDORQK | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODEQUIPE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERMETA | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| PROXNUMPEDFORCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| BLOQCOMIS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBSBLOQ | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| VLCORRENTE | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLLIMCRED | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| NUMCONSELHO | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| INSS | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| VLVENDAPREV | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| DTLIMENTREGADOC | DATE | Sem descrição | OPERACIONAL | — |
| MASKPREPOSTO | VARCHAR2(9) | Descricao coluna MASKPREPOSTO | OPERACIONAL | — |
| EXPORTADADOS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP2 | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| DTULTPAGCONSELHO | DATE | Sem descrição | OPERACIONAL | — |
| INSCMUNICIPAL | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| PRACA1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| PRACA2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| ENDERECO2 | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PERDESCMAX | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| EMAIL2 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| BLOQVENDATLMK | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| AREAATUACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLVENDAMINPED | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERCMETADEPTO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USADEBCREDRCA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCACRESCIMOVENDA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| NUMBANCOPOUP | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NUMCCORRENTEPOUP | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| NUMAGENCIAPOUP | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMDVCCORRENTEPOUP | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMDVAGENCIAPOUP | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HORAINICONEXAOPALM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOINICONEXAOPALM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORAFIMCONEXAOPALM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFIMCONEXAOPALM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| PROXCODCLIPALM | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTITENSPEDPREV | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| QTPEDPREV | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TELPROVEDOR | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| SENHAPOP | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| USURPOP | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| SERVSMTP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| SERVPOP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| USURDIALUP | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| SENHADIALUP | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| PERCACRESFV | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| ROTAMASTERFOODS | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| USURLOGIN | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| SENHALOGIN | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| USURDIRFV | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| DIRRECEPCAOFTP | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| DIRENVIOFTP | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| SERVFTP | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| USURFTP | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| SENHAFTP | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| PERMETAMETRO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PROXNUMPEDWEB | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODOPERACAO | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | Indica o tipo do RCA: Pessoa Física ou Pessoa Jurídica. | OPERACIONAL | — |
| PERMITEADIANTCOMISSAO | VARCHAR2(1) | Indica se o RCA poderá receber adiantamento de comissão, através da rotina 1266. | OPERACIONAL | — |
| INDICECPFECHCOMISSAO | VARCHAR2(1) | Indica o valor do índice para este RCA no lançamento de Contas a Pagar | OPERACIONAL | — |
| PERMAXVENDA | NUMBER(18,6) | . | OPERACIONAL | — |
| INDICERATEIOCOMISSAO | NUMBER(5,2) | Indice de rateio de comissão. | OPERACIONAL | — |
| USARRCAOPERADOR | VARCHAR2(1) | Usar RCA do operador da venda. | OPERACIONAL | — |
| PERCOMMETA | NUMBER(8,4) | Indica o percentual de comissão por meta. | OPERACIONAL | — |
| NUMCLIPOS | NUMBER(20,8) | Indice a meta de clientes para positivação. | OPERACIONAL | — |
| VLMAXTROCA | NUMBER(6,2) | Indica o valor máximo para troca. | OPERACIONAL | — |
| COMISSAOFIXA | NUMBER(10,2) | Indica o valor da comissão fixa para o RCA. | OPERACIONAL | — |
| CODMONITOR | NUMBER(8,0) | Indica o código do monitor de venda. | OPERACIONAL | — |
| CODPRACAPRINCIPAL | NUMBER(4,0) | Indica o código da praça principal. | OPERACIONAL | — |
| USACOBRANCACARTAO | VARCHAR2(1) | Usa cobrança cartão. | OPERACIONAL | — |
| EXPORTARECF | VARCHAR2(1) | Exportar RCA Auto Serviço. | OPERACIONAL | — |
| NUMCCORRENTEALFA | VARCHAR2(12) | Numero conta corrente alfa numérico. | OPERACIONAL | — |
| VALIDARACRESCDESCPRECOFIXO | VARCHAR2(1) | Validar acréscimo desconto preço fixo. | OPERACIONAL | — |
| CPFAUX | VARCHAR2(20) | Campo auxiliar para armazenar o cpf sem formatação. | OPERACIONAL | — |
| NUMNOTABLOCO1 | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da cidade | OPERACIONAL | — |
| CODBAIRRO | NUMBER(6,0) | código do bairro | OPERACIONAL | — |
| CODCONTACSRF | NUMBER(10,0) | Código da conta SRF | OPERACIONAL | — |
| PERCINSS | NUMBER(5,2) | Percentual de Inss. | OPERACIONAL | — |
| PERCCSRF | NUMBER(5,2) | Percentual de CRSF. | OPERACIONAL | — |
| PERCPISNFSERVICO | NUMBER(6,2) | Percentual de PIS. | OPERACIONAL | — |
| PERCCOFINSNFSERVICO | NUMBER(6,2) | Percentual de COFINS. | OPERACIONAL | — |
| PERCISS | NUMBER(4,2) | Percentual de ISS. | OPERACIONAL | — |
| PERCIRRF | NUMBER(4,2) | Percentual de IRRF. | OPERACIONAL | — |
| CODCONTAIRRF | NUMBER(10,0) | Código da conta IRRF. | OPERACIONAL | — |
| CODCONTAISS | NUMBER(10,0) | Código da conta ISS. | OPERACIONAL | — |
| CODCONTAINSS | NUMBER(10,0) | Código da conta INSS. | OPERACIONAL | — |
| CODCONTAPIS | NUMBER(10,0) | Código da conta PIS. | OPERACIONAL | — |
| CODCONTACOFINS | NUMBER(10,0) | Código da conta COFINS. | OPERACIONAL | — |
| EXPORTARPARAFORCAVENDAS | VARCHAR2(1) | Exportar para força de vendas | OPERACIONAL | — |
| DIRETORIOASSINATURA | VARCHAR2(200) | Diretório da Assinatura digitalizada do RCA | OPERACIONAL | — |
| MODELOPALM | VARCHAR2(30) | Armazena o Modelo do Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS1 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS2 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS3 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS4 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | OPERACIONAL | — |
| VISUALIZARPRODDEPTOSEC | VARCHAR2(1) | Visualizar produtos do departamento/secão | OPERACIONAL | — |
| CODCONTAB | VARCHAR2(12) | Conta Contábil | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Optante pelo regime de impostos simples nacional | OPERACIONAL | — |
| COMISSAOSERVICOPRESTADO | NUMBER(12,2) | Comissão RCA serviço prestado. | OPERACIONAL | — |
| FATORCOMISLIQ | NUMBER(18,6) | Fator para acréscimo do valor da comissão por liquidez da rot.1266. | OPERACIONAL | — |
| NUMDEPENDENTES | NUMBER(3,0) | Número de dependentes. | OPERACIONAL | — |
| EXPORTARCOMISSAOFOLHARM | VARCHAR2(1) | Exporta comissão do RCA para folha. | OPERACIONAL | — |
| CODROTA | NUMBER(4,0) | Código da rota do RCA. | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Latitude RCA | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Longitude RCA | OPERACIONAL | — |
| NUMSELOINICIAL | VARCHAR2(20) | Nro do selo inicial | OPERACIONAL | — |
| NUMSELOFINAL | VARCHAR2(20) | Nro do selo final | OPERACIONAL | — |
| NUMFORMINICIAL | NUMBER(10,0) | Nro do formulário da nf inicial | OPERACIONAL | — |
| NUMFORMFINAL | NUMBER(10,0) | Nro do formulário da nf final | OPERACIONAL | — |
| UTILIZASELOSEFAZ | VARCHAR2(1) | Utiliza controle de formulário sefaz | OPERACIONAL | — |
| SERIENF | VARCHAR2(3) | Série da Nota Fiscal | OPERACIONAL | — |
| USACONTROLEFORMSELOSEFAZ | VARCHAR2(1) | Utiliza o selo da sefaz | OPERACIONAL | — |
| PROXNUMFORM | NUMBER(10,0) | Próximo número do formulário | OPERACIONAL | — |
| PROXNUMSELO | NUMBER(10,0) | Próximo número do selo | OPERACIONAL | — |
| CODCONTASRF | NUMBER(10,0) | Código da conta SRF. | OPERACIONAL | — |
| NUMAIDF | VARCHAR2(30) | Número AIDF | OPERACIONAL | — |
| CPFTITULARCC | VARCHAR2(20) | CPF/CNPJ do titular da conta corrente | OPERACIONAL | — |
| CPFTITULARCP | VARCHAR2(20) | CPF/CNPJ do titular da conta poupança | OPERACIONAL | — |
| CONTRIBINDIVIDUALINSS | VARCHAR2(1) | Flag para dizer se o RCA eh contruibuinte individual do INSS | OPERACIONAL | — |
| NIT | VARCHAR2(20) | Número de Inscrição do Trabalhador | OPERACIONAL | — |
| PARTCLUBEITT | VARCHAR2(1) | Campo que informa se o RCA participa ou não do Clube ITT Colgate (Integração) | OPERACIONAL | — |
| DTFIMVIGCLUBEITT | DATE | Campo que informa a data final da vigência do RCA no Clube ITT Colgate (Integração) | OPERACIONAL | — |
| CHAPA_RM | VARCHAR2(16) | Chapa de identificação da RM | OPERACIONAL | — |
| CALCULARDSR | VARCHAR2(1) | Calcular Descanso Semanal Remunerado nas rotinas 1248, 1249 e 1266 | OPERACIONAL | — |
| TIPOCONTAPAGAMENTO | NUMBER(1,0) | Identifica qual conta será utilziada para pgamento "1 - Conta Corrente" e "2 - Conta Poupança" | OPERACIONAL | — |
| PERMITEPRODSEMDISTRIBUICAO | VARCHAR2(1) | Definine se será permitida a venda de produtos que não possuam distribuição vinculada para o RCA | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODUSURPG | VARCHAR2(6) | Código P&G | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
