# 📊 Tabela: PCMANIFDESTINATARIO

### Estrutura de Colunas e Restrições

             Tabela                Coluna   Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMANIFDESTINATARIO                CODIGO   NUMBER(10,0)                                            Código    CHAVE PRIMÁRIA (PK)                        —
PCMANIFDESTINATARIO         TIPODOCUMENTO    NUMBER(1,0)            0-NF-e 1-Cancelamento 2-Evento de CC-e            OPERACIONAL                        —
PCMANIFDESTINATARIO    DATARECEBDOCUMENTO           DATE                     Data recebimento do Documento            OPERACIONAL                        —
PCMANIFDESTINATARIO             CODFILIAL    VARCHAR2(2)                                  Código da Filial            OPERACIONAL                        —
PCMANIFDESTINATARIO                    UF    VARCHAR2(2)                                                UF            OPERACIONAL                        —
PCMANIFDESTINATARIO               CNPJCPF   VARCHAR2(18)                                       CNPJ ou CPF            OPERACIONAL                        —
PCMANIFDESTINATARIO                    IE   VARCHAR2(14)                                Inscricao Estadual            OPERACIONAL                        —
PCMANIFDESTINATARIO                  NOME   VARCHAR2(60)                                Nome/ Razão social            OPERACIONAL                        —
PCMANIFDESTINATARIO              CHAVENFE   VARCHAR2(44)                                         Chave Nfe            OPERACIONAL                        —
PCMANIFDESTINATARIO           DATAENTRADA           DATE                     Data de entrada da mercadoria            OPERACIONAL                        —
PCMANIFDESTINATARIO           DATAEMISSAO           DATE                         Data de emissão Nfe e CCe            OPERACIONAL                        —
PCMANIFDESTINATARIO              TIPONOTA    NUMBER(1,0)                                 0=Entrada 1=Saída            OPERACIONAL                        —
PCMANIFDESTINATARIO         FINALIDADENFE    NUMBER(1,0)   1=NF-e Normal 2=NF-e Complementar 3=NF-e Ajuste            OPERACIONAL                        —
PCMANIFDESTINATARIO           DIGESTVALUE   VARCHAR2(28)                    DigestValue da NF-e Autorizada            OPERACIONAL                        —
PCMANIFDESTINATARIO           SITUACAONFE    NUMBER(1,0)               1=Autorizada 2=Cancelada 3=Denegada            OPERACIONAL                        —
PCMANIFDESTINATARIO    SITCONFIRMACAODEST    NUMBER(1,0)                         Confirmação Destinatário:            OPERACIONAL                        —
PCMANIFDESTINATARIO  DATAAUTORIZACAOSEFAZ           DATE         Data e Hora de autorização de uso da NF-e            OPERACIONAL                        —
PCMANIFDESTINATARIO            VLTOTALNFE   NUMBER(13,2)                               Valor total da NF-e            OPERACIONAL                        —
PCMANIFDESTINATARIO            TIPOEVENTO    NUMBER(6,0)                               Código do de evento            OPERACIONAL                        —
PCMANIFDESTINATARIO             SEQEVENTO    NUMBER(2,0)                              Sequencial do evento            OPERACIONAL                        —
PCMANIFDESTINATARIO       DESCRICAOEVENTO   VARCHAR2(60)                               Descrição do Evento            OPERACIONAL                        —
PCMANIFDESTINATARIO              CORRECAO VARCHAR2(1000)                             Descrição da Correção            OPERACIONAL                        —
PCMANIFDESTINATARIO        FEZDOWNLOADXML    VARCHAR2(1)                             Ralização do download            OPERACIONAL                        —
PCMANIFDESTINATARIO              AMBIENTE    VARCHAR2(1)                                     Ambiente NFe.            OPERACIONAL                        —
PCMANIFDESTINATARIO                   NSU   NUMBER(15,0)                        Numero de Sequencia Unica.            OPERACIONAL                        —
PCMANIFDESTINATARIO         JUSTIFICATIVA  VARCHAR2(255)          Justificativa da operação não realizada.            OPERACIONAL                        —
PCMANIFDESTINATARIO             CODSTATUS   NUMBER(10,0)                                 Codigo do Status.            OPERACIONAL                        —
PCMANIFDESTINATARIO            DESCSTATUS  VARCHAR2(255)                               Descrição do Status            OPERACIONAL                        —
PCMANIFDESTINATARIO            NUMEROLOTE   NUMBER(10,0)                                    Numero de lote            OPERACIONAL                        —
PCMANIFDESTINATARIO SITCONFIRMACAODESTANT    NUMBER(1,0)       Situacao de confirmação destinatario Atual.            OPERACIONAL                        —
PCMANIFDESTINATARIO             IDREMESSA   NUMBER(10,0)                        Id de remessa manifestação            OPERACIONAL                        —
PCMANIFDESTINATARIO     IDREMESSADOWNLOAD   NUMBER(10,0)                            Id de remessa download            OPERACIONAL                        —
PCMANIFDESTINATARIO     CODSTATUSDOWNLOAD   NUMBER(10,0)                         Código do Status Download            OPERACIONAL                        —
PCMANIFDESTINATARIO    DESCSTATUSDOWNLOAD  VARCHAR2(255)                      Descrição do Status Download            OPERACIONAL                        —
PCMANIFDESTINATARIO               MAQUINA   VARCHAR2(64)                     Maquina que realizou o evento            OPERACIONAL                        —
PCMANIFDESTINATARIO              PROGRAMA   VARCHAR2(64)          Programa ou rotina que realizou o evento            OPERACIONAL                        —
PCMANIFDESTINATARIO               USUARIO   VARCHAR2(30)               Usuário do SO que realizou o evento            OPERACIONAL                        —
PCMANIFDESTINATARIO        QTDEREPROCDOCE    NUMBER(6,0) Quantidade vezes que o documento foi reprocessado            OPERACIONAL                        —
PCMANIFDESTINATARIO       PROTOCOLOEVENTO   VARCHAR2(20)                      Protocolo do evento na Sefaz            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*