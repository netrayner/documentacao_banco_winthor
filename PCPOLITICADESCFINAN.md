# 📊 Tabela: PCPOLITICADESCFINAN

### Estrutura de Colunas e Restrições

             Tabela             Coluna  Tipo/Tamanho                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPOLITICADESCFINAN    CODPOLITICADESC  NUMBER(10,0)                                     Código da Política de Desconto Financeiro    CHAVE PRIMÁRIA (PK)                        —
PCPOLITICADESCFINAN         CODCLIENTE   NUMBER(6,0)                                                           Cliente Relacionado            OPERACIONAL                        —
PCPOLITICADESCFINAN         CODPRODUTO   NUMBER(6,0)                                                       Produto Para o desconto            OPERACIONAL                        —
PCPOLITICADESCFINAN          CODFILIAL   VARCHAR2(2)                                                              Código da Filial            OPERACIONAL                        —
PCPOLITICADESCFINAN          NUMREGIAO   NUMBER(4,0)                                                             Região do cliente            OPERACIONAL                        —
PCPOLITICADESCFINAN           DTINICIO          DATE                                        Data de Inicio da Vigencia do desconto            OPERACIONAL                        —
PCPOLITICADESCFINAN              DTFIM          DATE                                            Data Final da Vigência do Desconto            OPERACIONAL                        —
PCPOLITICADESCFINAN            CODEPTO   NUMBER(6,0)                                                        Código do Departamento            OPERACIONAL                        —
PCPOLITICADESCFINAN            PERDESC   NUMBER(8,2)                                                        Percentual do Desconto            OPERACIONAL                        —
PCPOLITICADESCFINAN    CODFUNCCADASTRO   NUMBER(8,0)                     Código do Funcionário de cadastrou a política de desconto            OPERACIONAL                        —
PCPOLITICADESCFINAN         DTCADASTRO          DATE                                                  Data do Cadastro da Política            OPERACIONAL                        —
PCPOLITICADESCFINAN    CODFUNCULTALTER   NUMBER(8,0)                                  Código do Funcionário que alterou a politica            OPERACIONAL                        —
PCPOLITICADESCFINAN         DTULTALTER          DATE                                                             Data da Alteração            OPERACIONAL                        —
PCPOLITICADESCFINAN          CODFORNEC   NUMBER(6,0)                               Código do Fornecedor para o Desconto Financeiro            OPERACIONAL                        —
PCPOLITICADESCFINAN             CODSEC   NUMBER(6,0)                                   Código da seção para a politica de desconto            OPERACIONAL                        —
PCPOLITICADESCFINAN      VLMAXDESCONTO  NUMBER(22,6)                  Valor máximo de desconto que poderá ser aplicado na campanha            OPERACIONAL                        —
PCPOLITICADESCFINAN        VENDABALCAO   VARCHAR2(1)                     Define se a campanha deverá ser validada na venda Balcão.            OPERACIONAL                        —
PCPOLITICADESCFINAN VENDABALCAORESERVA   VARCHAR2(1)             Define se a campanha deverá ser validada na venda Balcão Reserva.            OPERACIONAL                        —
PCPOLITICADESCFINAN      VENDATELEMARK   VARCHAR2(1)                    Define se a campanha deverá ser validada no Telemarketing.            OPERACIONAL                        —
PCPOLITICADESCFINAN    VENDACALLCENTER   VARCHAR2(1)                      Define se a campanha deverá ser validada no Call Center.            OPERACIONAL                        —
PCPOLITICADESCFINAN            VENDAFV   VARCHAR2(1)                  Define se a campanha deverá ser validada no Força de Vendas.            OPERACIONAL                        —
PCPOLITICADESCFINAN         OBSERVACAO VARCHAR2(500)                                 Observação da politica de desconto financeira            OPERACIONAL                        —
PCPOLITICADESCFINAN    TIPODATADESCFIN   VARCHAR2(1) Indica qual data sera utilizada para gerar o desconto financeiro da campanha.            OPERACIONAL                        —
PCPOLITICADESCFINAN           CODPLPAG   NUMBER(4,0)                                                  Código do plano de pagamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*