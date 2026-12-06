# 📊 Tabela: PCCONCILIACARTAO

### Estrutura de Colunas e Restrições

          Tabela            Coluna Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONCILIACARTAO            DUPLIC NUMBER(10,0)                                                   Campo para armazenar o número da duplicata.            OPERACIONAL                        —
PCCONCILIACARTAO             PREST  VARCHAR2(2)                                                Campo para armazenar a prestação da duplicata.    CHAVE PRIMÁRIA (PK)                        —
PCCONCILIACARTAO         DTEMISSAO         DATE                                                       Campo para armazenar a data de emissão.            OPERACIONAL                        —
PCCONCILIACARTAO            DTVENC         DATE                                                    Campo para armazenar a data de vencimento.            OPERACIONAL                        —
PCCONCILIACARTAO             VALOR NUMBER(10,2)                                                       Campo para armazenar o valor do título.            OPERACIONAL                        —
PCCONCILIACARTAO               NSU VARCHAR2(15)                                                         Campo para armazenar o NSU do título.    CHAVE PRIMÁRIA (PK)                        —
PCCONCILIACARTAO     CODAUTORIZTEF  NUMBER(6,0)                                    Campo para armazenar o código de autorização da venda TEF.    CHAVE PRIMÁRIA (PK)                        —
PCCONCILIACARTAO         CODFILIAL  VARCHAR2(2)                                                      Campo para armazenar o código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCCONCILIACARTAO      CODADMCARTAO  VARCHAR2(3)                                    Campo para armazenar o código da administradora de cartão.            OPERACIONAL                        —
PCCONCILIACARTAO         NUMCARTAO VARCHAR2(30)                                                      Campo para armazenar o número do cartão.            OPERACIONAL                        —
PCCONCILIACARTAO  NUMLOTECARTAOTEF VARCHAR2(40)                     Campo para armazenar o número do lote gerado para conciliação de cartões.            OPERACIONAL                        —
PCCONCILIACARTAO         DTVENCANT         DATE           Campo para armazenar a data de do contas a receber antes de realizar a conciliação.            OPERACIONAL                        —
PCCONCILIACARTAO CODFUNCCONCILVENC  NUMBER(8,0)        Campo para armazenar o código do funcionário que realizou a conciliação de vencimento.            OPERACIONAL                        —
PCCONCILIACARTAO      DTCONCILVENC         DATE                              Campo para armazenar a data e hora de conciliação do vencimento.            OPERACIONAL                        —
PCCONCILIACARTAO            NSUANT VARCHAR2(15)           Campo para armazenar a data de do contas a receber antes de realizar a conciliação.            OPERACIONAL                        —
PCCONCILIACARTAO     CODFUNCCONCIL  NUMBER(8,0)          Campo para armazenar o código do funcionário que realizou a conciliação dos títulos.            OPERACIONAL                        —
PCCONCILIACARTAO          DTCONCIL         DATE                                Campo para armazenar a data e hora de conciliação dos títulos.            OPERACIONAL                        —
PCCONCILIACARTAO      DTEMISSAOANT         DATE                    Campo para armazenar a data de emissão anterior à conciliação dos títulos.            OPERACIONAL                        —
PCCONCILIACARTAO  CODAUTORIZTEFANT  NUMBER(6,0) Campo para armazenar o código de autorização da venda TEF anterior à conciliação dos títulos.            OPERACIONAL                        —
PCCONCILIACARTAO      TIPOREGISTRO  VARCHAR2(6)                                        Campo para identificar o tipo da operação do registro.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*