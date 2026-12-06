# 📊 Tabela: PCUSUARI

### Estrutura de Colunas e Restrições

  Tabela                     Coluna  Tipo/Tamanho                                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCUSUARI                    CODUSUR   NUMBER(4,0)                                                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCUSUARI                       NOME  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      SENHA  VARCHAR2(10)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   TIPOVEND   VARCHAR2(2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    PERCENT   NUMBER(4,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   PERCENT2   NUMBER(6,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   ENDERECO  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     CIDADE  VARCHAR2(15)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     ESTADO   VARCHAR2(2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                        CEP   VARCHAR2(9)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  TELEFONE1  VARCHAR2(13)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  TELEFONE2  VARCHAR2(13)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                        CPF  VARCHAR2(20)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                         CI  VARCHAR2(20)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                        FAX  VARCHAR2(13)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                        BIP  VARCHAR2(20)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      MENS1  VARCHAR2(60)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      MENS2  VARCHAR2(60)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      MENS3  VARCHAR2(60)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      MENS4  VARCHAR2(60)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   BLOQUEIO   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   DTINICIO          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  DTTERMINO          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     MOTIVO  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     DTNASC          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      FIRMA  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                        CGC  VARCHAR2(20)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     BAIRRO  VARCHAR2(25)                                                                    Bairro do cadastro de usuário            OPERACIONAL                        —
PCUSUARI              CODSUPERVISOR   NUMBER(4,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    CONJUGE  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               DTNASCONJUGE          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  TIPOFIRMA   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     NUMDEP   NUMBER(2,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 DTULTVENDA          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               DTENTREGADOC          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             CODCOMOCLIENTE   NUMBER(6,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  CCORRENTE   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                      EMAIL VARCHAR2(100)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              DTINFORMATIZA          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              NUMSERIEEQUIP  NUMBER(10,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 PROXNUMPED  NUMBER(14,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  ULTNUMPED  NUMBER(10,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   NUMBANCO   NUMBER(3,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 NUMAGENCIA   NUMBER(4,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               NUMDVAGENCIA   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               NUMCCORRENTE  NUMBER(12,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             NUMDVCCORRENTE   VARCHAR2(2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             DTULTALTERACAO          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 DTEXCLUSAO          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 VENDEDORQK   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  CODEQUIPE   NUMBER(4,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    PERMETA  NUMBER(10,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  CODFILIAL   VARCHAR2(2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                       OBS1  VARCHAR2(80)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                       OBS2  VARCHAR2(80)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI            PROXNUMPEDFORCA  NUMBER(10,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  BLOQCOMIS   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    OBSBLOQ  VARCHAR2(30)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 VLCORRENTE  NUMBER(10,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  VLLIMCRED  NUMBER(10,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                NUMCONSELHO  VARCHAR2(20)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                       INSS  NUMBER(12,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                VLVENDAPREV  NUMBER(12,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 CODDISTRIB   VARCHAR2(4)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI            DTLIMENTREGADOC          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               MASKPREPOSTO   VARCHAR2(9)                                                                    Descricao coluna MASKPREPOSTO            OPERACIONAL                        —
PCUSUARI               EXPORTADADOS   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             NUMSERIEEQUIP2  VARCHAR2(15)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI           DTULTPAGCONSELHO          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              INSCMUNICIPAL  VARCHAR2(15)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     PRACA1  VARCHAR2(80)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     PRACA2  VARCHAR2(80)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  ENDERECO2  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 PERDESCMAX   NUMBER(5,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                     EMAIL2 VARCHAR2(100)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              BLOQVENDATLMK   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                AREAATUACAO   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              VLVENDAMINPED  NUMBER(12,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              PERCMETADEPTO  NUMBER(10,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               TIPOCOMISSAO   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              USADEBCREDRCA   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI         PERCACRESCIMOVENDA   NUMBER(5,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               NUMBANCOPOUP   NUMBER(3,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI           NUMCCORRENTEPOUP  NUMBER(12,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             NUMAGENCIAPOUP   NUMBER(4,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI         NUMDVCCORRENTEPOUP   VARCHAR2(2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI           NUMDVAGENCIAPOUP   VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI         HORAINICONEXAOPALM   NUMBER(2,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI       MINUTOINICONEXAOPALM   NUMBER(2,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI         HORAFIMCONEXAOPALM   NUMBER(2,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI       MINUTOFIMCONEXAOPALM   NUMBER(2,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             PROXCODCLIPALM   NUMBER(6,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             QTITENSPEDPREV  NUMBER(14,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  QTPEDPREV  NUMBER(14,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                TELPROVEDOR  VARCHAR2(15)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   SENHAPOP  VARCHAR2(10)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    USURPOP  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   SERVSMTP  VARCHAR2(30)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    SERVPOP  VARCHAR2(30)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 USURDIALUP  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                SENHADIALUP  VARCHAR2(12)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                PERCACRESFV   NUMBER(8,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI            ROTAMASTERFOODS  VARCHAR2(20)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  NUMPEDECF  NUMBER(10,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  USURLOGIN  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 SENHALOGIN  VARCHAR2(10)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  USURDIRFV  VARCHAR2(50)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI             DIRRECEPCAOFTP  VARCHAR2(50)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                DIRENVIOFTP  VARCHAR2(50)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    SERVFTP  VARCHAR2(50)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                    USURFTP  VARCHAR2(40)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                   SENHAFTP  VARCHAR2(10)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI               PERMETAMETRO  NUMBER(10,2)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI              PROXNUMPEDWEB  NUMBER(10,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                CODOPERACAO   VARCHAR2(3)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                 TIPOPESSOA   VARCHAR2(1)                                         Indica o tipo do RCA: Pessoa Física ou Pessoa Jurídica.             OPERACIONAL                        —
PCUSUARI      PERMITEADIANTCOMISSAO   VARCHAR2(1)                Indica se o RCA poderá receber adiantamento de comissão, através da rotina 1266.             OPERACIONAL                        —
PCUSUARI       INDICECPFECHCOMISSAO   VARCHAR2(1)                          Indica o valor do índice para este RCA no lançamento de Contas a Pagar             OPERACIONAL                        —
PCUSUARI                PERMAXVENDA  NUMBER(18,6)                                                                                               .             OPERACIONAL                        —
PCUSUARI       INDICERATEIOCOMISSAO   NUMBER(5,2)                                                                   Indice de rateio de comissão.             OPERACIONAL                        —
PCUSUARI            USARRCAOPERADOR   VARCHAR2(1)                                                                  Usar RCA do operador da venda.             OPERACIONAL                        —
PCUSUARI                 PERCOMMETA   NUMBER(8,4)                                                       Indica o percentual de comissão por meta.             OPERACIONAL                        —
PCUSUARI                  NUMCLIPOS  NUMBER(20,8)                                                     Indice a meta de clientes para positivação.             OPERACIONAL                        —
PCUSUARI                 VLMAXTROCA   NUMBER(6,2)                                                                Indica o valor máximo para troca.            OPERACIONAL                        —
PCUSUARI               COMISSAOFIXA  NUMBER(10,2)                                                      Indica o valor da comissão fixa para o RCA.            OPERACIONAL                        —
PCUSUARI                 CODMONITOR   NUMBER(8,0)                                                             Indica o código do monitor de venda.            OPERACIONAL                        —
PCUSUARI          CODPRACAPRINCIPAL   NUMBER(4,0)                                                              Indica o código da praça principal.            OPERACIONAL                        —
PCUSUARI          USACOBRANCACARTAO   VARCHAR2(1)                                                                             Usa cobrança cartão.            OPERACIONAL                        —
PCUSUARI                EXPORTARECF   VARCHAR2(1)                                                                       Exportar RCA Auto Serviço.            OPERACIONAL                        —
PCUSUARI           NUMCCORRENTEALFA  VARCHAR2(12)                                                             Numero conta corrente alfa numérico.            OPERACIONAL                        —
PCUSUARI VALIDARACRESCDESCPRECOFIXO   VARCHAR2(1)                                                           Validar acréscimo desconto preço fixo.            OPERACIONAL                        —
PCUSUARI                     CPFAUX  VARCHAR2(20)                                              Campo auxiliar para armazenar o cpf sem formatação.            OPERACIONAL                        —
PCUSUARI              NUMNOTABLOCO1  VARCHAR2(10)                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  CODCIDADE   NUMBER(6,0)                                                                                 Código da cidade            OPERACIONAL                        —
PCUSUARI                  CODBAIRRO   NUMBER(6,0)                                                                                 código do bairro            OPERACIONAL                        —
PCUSUARI               CODCONTACSRF  NUMBER(10,0)                                                                              Código da conta SRF            OPERACIONAL                        —
PCUSUARI                   PERCINSS   NUMBER(5,2)                                                                              Percentual de Inss.            OPERACIONAL                        —
PCUSUARI                   PERCCSRF   NUMBER(5,2)                                                                              Percentual de CRSF.            OPERACIONAL                        —
PCUSUARI           PERCPISNFSERVICO   NUMBER(6,2)                                                                               Percentual de PIS.            OPERACIONAL                        —
PCUSUARI        PERCCOFINSNFSERVICO   NUMBER(6,2)                                                                            Percentual de COFINS.            OPERACIONAL                        —
PCUSUARI                    PERCISS   NUMBER(4,2)                                                                               Percentual de ISS.            OPERACIONAL                        —
PCUSUARI                   PERCIRRF   NUMBER(4,2)                                                                              Percentual de IRRF.            OPERACIONAL                        —
PCUSUARI               CODCONTAIRRF  NUMBER(10,0)                                                                            Código da conta IRRF.            OPERACIONAL                        —
PCUSUARI                CODCONTAISS  NUMBER(10,0)                                                                             Código da conta ISS.            OPERACIONAL                        —
PCUSUARI               CODCONTAINSS  NUMBER(10,0)                                                                            Código da conta INSS.            OPERACIONAL                        —
PCUSUARI                CODCONTAPIS  NUMBER(10,0)                                                                             Código da conta PIS.            OPERACIONAL                        —
PCUSUARI             CODCONTACOFINS  NUMBER(10,0)                                                                          Código da conta COFINS.            OPERACIONAL                        —
PCUSUARI    EXPORTARPARAFORCAVENDAS   VARCHAR2(1)                                                                    Exportar para força de vendas            OPERACIONAL                        —
PCUSUARI        DIRETORIOASSINATURA VARCHAR2(200)                                                      Diretório da Assinatura digitalizada do RCA            OPERACIONAL                        —
PCUSUARI                 MODELOPALM  VARCHAR2(30)                                                        Armazena o Modelo do Palm em poder do RCA            OPERACIONAL                        —
PCUSUARI            OBSFORCAVENDAS1  VARCHAR2(80)                                                    Observações referente ao Palm em poder do RCA            OPERACIONAL                        —
PCUSUARI            OBSFORCAVENDAS2  VARCHAR2(80)                                                    Observações referente ao Palm em poder do RCA            OPERACIONAL                        —
PCUSUARI            OBSFORCAVENDAS3  VARCHAR2(80)                                                    Observações referente ao Palm em poder do RCA            OPERACIONAL                        —
PCUSUARI            OBSFORCAVENDAS4  VARCHAR2(80)                                                    Observações referente ao Palm em poder do RCA            OPERACIONAL                        —
PCUSUARI          CODIGOCENTROCUSTO  VARCHAR2(40)                                                                        Código do centro de custo            OPERACIONAL                        —
PCUSUARI     VISUALIZARPRODDEPTOSEC   VARCHAR2(1)                                                        Visualizar produtos do departamento/secão            OPERACIONAL                        —
PCUSUARI                  CODCONTAB  VARCHAR2(12)                                                                                   Conta Contábil            OPERACIONAL                        —
PCUSUARI            SIMPLESNACIONAL   VARCHAR2(1)                                                 Optante pelo regime de impostos simples nacional            OPERACIONAL                        —
PCUSUARI    COMISSAOSERVICOPRESTADO  NUMBER(12,2)                                                                   Comissão RCA serviço prestado.            OPERACIONAL                        —
PCUSUARI              FATORCOMISLIQ  NUMBER(18,6)                              Fator para acréscimo do valor da comissão por liquidez da rot.1266.            OPERACIONAL                        —
PCUSUARI             NUMDEPENDENTES   NUMBER(3,0)                                                                           Número de dependentes.            OPERACIONAL                        —
PCUSUARI    EXPORTARCOMISSAOFOLHARM   VARCHAR2(1)                                                              Exporta comissão do RCA para folha.            OPERACIONAL                        —
PCUSUARI                    CODROTA   NUMBER(4,0)                                                                           Código da rota do RCA.            OPERACIONAL                        —
PCUSUARI                   LATITUDE  VARCHAR2(20)                                                                                     Latitude RCA            OPERACIONAL                        —
PCUSUARI                  LONGITUDE  VARCHAR2(20)                                                                                    Longitude RCA            OPERACIONAL                        —
PCUSUARI             NUMSELOINICIAL  VARCHAR2(20)                                                                              Nro do selo inicial            OPERACIONAL                        —
PCUSUARI               NUMSELOFINAL  VARCHAR2(20)                                                                                Nro do selo final            OPERACIONAL                        —
PCUSUARI             NUMFORMINICIAL  NUMBER(10,0)                                                                  Nro do formulário da nf inicial            OPERACIONAL                        —
PCUSUARI               NUMFORMFINAL  NUMBER(10,0)                                                                    Nro do formulário da nf final            OPERACIONAL                        —
PCUSUARI           UTILIZASELOSEFAZ   VARCHAR2(1)                                                             Utiliza controle de formulário sefaz            OPERACIONAL                        —
PCUSUARI                    SERIENF   VARCHAR2(3)                                                                             Série da Nota Fiscal            OPERACIONAL                        —
PCUSUARI   USACONTROLEFORMSELOSEFAZ   VARCHAR2(1)                                                                          Utiliza o selo da sefaz            OPERACIONAL                        —
PCUSUARI                PROXNUMFORM  NUMBER(10,0)                                                                     Próximo número do formulário            OPERACIONAL                        —
PCUSUARI                PROXNUMSELO  NUMBER(10,0)                                                                           Próximo número do selo            OPERACIONAL                        —
PCUSUARI                CODCONTASRF  NUMBER(10,0)                                                                             Código da conta SRF.            OPERACIONAL                        —
PCUSUARI                    NUMAIDF  VARCHAR2(30)                                                                                      Número AIDF            OPERACIONAL                        —
PCUSUARI               CPFTITULARCC  VARCHAR2(20)                                                            CPF/CNPJ do titular da conta corrente            OPERACIONAL                        —
PCUSUARI               CPFTITULARCP  VARCHAR2(20)                                                            CPF/CNPJ do titular da conta poupança            OPERACIONAL                        —
PCUSUARI      CONTRIBINDIVIDUALINSS   VARCHAR2(1)                                     Flag para dizer se o RCA eh contruibuinte individual do INSS            OPERACIONAL                        —
PCUSUARI                        NIT  VARCHAR2(20)                                                               Número de Inscrição do Trabalhador            OPERACIONAL                        —
PCUSUARI               PARTCLUBEITT   VARCHAR2(1)                    Campo que informa se o RCA participa ou não do Clube ITT Colgate (Integração)            OPERACIONAL                        —
PCUSUARI           DTFIMVIGCLUBEITT          DATE              Campo que informa a data final da vigência do RCA no Clube ITT Colgate (Integração)            OPERACIONAL                        —
PCUSUARI                   CHAPA_RM  VARCHAR2(16)                                                                     Chapa de identificação da RM            OPERACIONAL                        —
PCUSUARI                CALCULARDSR   VARCHAR2(1)                               Calcular Descanso Semanal Remunerado nas rotinas 1248, 1249 e 1266            OPERACIONAL                        —
PCUSUARI         TIPOCONTAPAGAMENTO   NUMBER(1,0)   Identifica qual conta será utilziada para pgamento "1 - Conta Corrente" e "2 - Conta Poupança"            OPERACIONAL                        —
PCUSUARI PERMITEPRODSEMDISTRIBUICAO   VARCHAR2(1) Definine se será permitida a venda de produtos que não possuam distribuição vinculada para o RCA            OPERACIONAL                        —
PCUSUARI                 DTMXSALTER          DATE                                                                                              Sem descrição            OPERACIONAL                        —
PCUSUARI                  CODUSURPG   VARCHAR2(6)                                                                                       Código P&G            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*