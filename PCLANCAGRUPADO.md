# 📊 Tabela: PCLANCAGRUPADO

### Estrutura de Colunas e Restrições

        Tabela                Coluna  Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANCAGRUPADO        CODAGRUPAMENTO  NUMBER(10,0)                                                           Código do Agrupamento    CHAVE PRIMÁRIA (PK)                        —
PCLANCAGRUPADO             CODFILIAL   VARCHAR2(2)                                                                Código da Filial            OPERACIONAL                        —
PCLANCAGRUPADO                DTLANC          DATE                                                              Data do Lançamento            OPERACIONAL                        —
PCLANCAGRUPADO          TIPOPARCEIRO   VARCHAR2(1)                                              Tipo do Parceiro do Contas á Pagar            OPERACIONAL                        —
PCLANCAGRUPADO           CODPARCEIRO   NUMBER(9,0)                                            Código do Parceiro do Contas á Pagar            OPERACIONAL                        —
PCLANCAGRUPADO              PARCEIRO  VARCHAR2(60)                                                                Nome do Parceiro            OPERACIONAL                        —
PCLANCAGRUPADO                 VALOR  NUMBER(12,2)                                                                 Valor do Título            OPERACIONAL                        —
PCLANCAGRUPADO                BOLETO   VARCHAR2(1)                                                         Se esse Título é Boleto            OPERACIONAL                        —
PCLANCAGRUPADO            FORMAPAGTO   VARCHAR2(4)                                                              Forma de Pagamento            OPERACIONAL                        —
PCLANCAGRUPADO           TIPOSERVICO   VARCHAR2(2)                                                                 Tipo do Serviço            OPERACIONAL                        —
PCLANCAGRUPADO           CODCOBSEFAZ   VARCHAR2(4)                               Código da Cobrança no SEFAZ - Regra no Fornecedor            OPERACIONAL                        —
PCLANCAGRUPADO        LINHADIGITAVEL  VARCHAR2(70)                                                       Linha Digitável do Título            OPERACIONAL                        —
PCLANCAGRUPADO           CODIGOBARRA  VARCHAR2(44)                                                      Código de Barras do Título            OPERACIONAL                        —
PCLANCAGRUPADO       CODTIPOCHAVEPIX   VARCHAR2(2)                                                     Código do Tipo da Chave PIX            OPERACIONAL                        —
PCLANCAGRUPADO          TIPOCHAVEPIX  VARCHAR2(20)                             Descrição da Chave PIX, Conforme o Código Escolhido            OPERACIONAL                        —
PCLANCAGRUPADO              CHAVEPIX VARCHAR2(100)                                                                    Chave do PIX            OPERACIONAL                        —
PCLANCAGRUPADO             QRCODEPIX VARCHAR2(500)                                                                   QRCODE do PIX            OPERACIONAL                        —
PCLANCAGRUPADO      NUMBCODESTTRANSF   NUMBER(4,0)                                       Número do Banco para Transferência ou TED            OPERACIONAL                        —
PCLANCAGRUPADO       NUMAGDESTTRANSF   NUMBER(6,0)                                     Número da Agência para Transferência ou TED            OPERACIONAL                        —
PCLANCAGRUPADO       NUMCCDESTTRANSF  NUMBER(12,0)                              Número da Conta Corrente para Transferência ou TED            OPERACIONAL                        —
PCLANCAGRUPADO       NUMDVDESTTRANSF   VARCHAR2(2)                  Dígito Verificador da Conta Corrente para Transferência ou TED            OPERACIONAL                        —
PCLANCAGRUPADO                DTVENC          DATE                                                    Data de Vencimento do Título            OPERACIONAL                        —
PCLANCAGRUPADO               DTBAIXA          DATE                                                         Data de Baixa de Título            OPERACIONAL                        —
PCLANCAGRUPADO        DTESTORNOBAIXA          DATE                                                        Data de Estorno da Baixa            OPERACIONAL                        —
PCLANCAGRUPADO         DTCOMPETENCIA          DATE                                                Data de Competência do Pagamento            OPERACIONAL                        —
PCLANCAGRUPADO       CODFUNCINCLUSAO   NUMBER(8,0)                                      Código do Funcionário que Incluiu o Título            OPERACIONAL                        —
PCLANCAGRUPADO   CODFUNCULTALTERACAO   NUMBER(8,0)                                  Código do Funcionário que fez última Alteração            OPERACIONAL                        —
PCLANCAGRUPADO          CODFUNCBAIXA   NUMBER(8,0)                                      Código do Funcionário que Executou a Baixa            OPERACIONAL                        —
PCLANCAGRUPADO   CODFUNCESTORNOBAIXA   NUMBER(8,0)                           Código do Funcionário que Executou o Estorno da Baixa            OPERACIONAL                        —
PCLANCAGRUPADO     CODROTINAINCLUSAO  VARCHAR2(40)                                           Código da Rotina que Incluiu o Título            OPERACIONAL                        —
PCLANCAGRUPADO        CODROTINABAIXA  VARCHAR2(40)                                            Código da Rotina que Baixou o Título            OPERACIONAL                        —
PCLANCAGRUPADO CODROTINAULTALTERACAO  VARCHAR2(40)                                     Código da Rotina que fez a Última Alteração            OPERACIONAL                        —
PCLANCAGRUPADO              DTCANCEL          DATE                                             Data de Cancelamento do Agrupamento            OPERACIONAL                        —
PCLANCAGRUPADO         CODFUNCCANCEL   NUMBER(8,0)                                Código do Funcionário que Cancelou o Agrupamento            OPERACIONAL                        —
PCLANCAGRUPADO            NUMBORDERO   NUMBER(6,0)                                                               Número do Borderô            OPERACIONAL                        —
PCLANCAGRUPADO              DTBORDER          DATE                                                     Data da Inclusão em Borderô            OPERACIONAL                        —
PCLANCAGRUPADO          VPAGOBORDERO  NUMBER(14,2)                                                           Valor Pago no Borderô            OPERACIONAL                        —
PCLANCAGRUPADO                 VPAGO  NUMBER(12,2)                                                                      Valor Pago            OPERACIONAL                        —
PCLANCAGRUPADO         NUMSEQBORDERO   NUMBER(6,0)                                                     Sequência Dentro do Borderô            OPERACIONAL                        —
PCLANCAGRUPADO             NUMCHEQUE  VARCHAR2(20)                                                 Número do Cheque para Pagamento            OPERACIONAL                        —
PCLANCAGRUPADO                DTCHEQ          DATE                                                      Data da Inclusão em Cheque            OPERACIONAL                        —
PCLANCAGRUPADO        PORTADORCHEQUE  VARCHAR2(40)                                                              Portador do Cheque            OPERACIONAL                        —
PCLANCAGRUPADO              NUMBANCO   NUMBER(4,0)                                                Número do Banco onde foi Baixado            OPERACIONAL                        —
PCLANCAGRUPADO              TIPOLANC   VARCHAR2(1)                         Tipo do Lançamento - Confirmado (C) ou Provisionado (P)            OPERACIONAL                        —
PCLANCAGRUPADO          AUTENTICACAO  VARCHAR2(64)                             Autenticação Enviada pelo Banco no ato do Pagamento            OPERACIONAL                        —
PCLANCAGRUPADO            ASSINATURA  VARCHAR2(40)                                         Usuário que Assinou o Cheque ou Borderô            OPERACIONAL                        —
PCLANCAGRUPADO          DTASSINATURA          DATE                                                              Data da Assinatura            OPERACIONAL                        —
PCLANCAGRUPADO                 MOEDA   VARCHAR2(1)                                                     Moeda que foi feito a Baixa            OPERACIONAL                        —
PCLANCAGRUPADO           AGENDAMENTO   VARCHAR2(1)                                                 Se é Pagamento Borderô Agendado            OPERACIONAL                        —
PCLANCAGRUPADO         DTAGENDAMENTO          DATE                                   Data de Agrupamento para Pagamento do Borderô            OPERACIONAL                        —
PCLANCAGRUPADO           DTIMPRESSAO          DATE                                           Data de Impressão do Borderô / Cheque            OPERACIONAL                        —
PCLANCAGRUPADO             HISTORICO VARCHAR2(200)                                                         Histórico do lançamento            OPERACIONAL                        —
PCLANCAGRUPADO             NFSERVICO   VARCHAR2(1) Campo para indicar se o título gerado é referente a uma nota fiscal de serviço.            OPERACIONAL                        —
PCLANCAGRUPADO        NUMNOTASERVICO  VARCHAR2(60)                                                      Número da nota de serviço             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*