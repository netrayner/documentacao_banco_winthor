# 📊 Tabela: PCMENSAGEMLOGFALHA

### Estrutura de Colunas e Restrições

            Tabela         Coluna   Tipo/Tamanho                                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMENSAGEMLOGFALHA        CODMENS   NUMBER(10,0)                                                                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMENSAGEMLOGFALHA     DTREGISTRO           DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCMENSAGEMLOGFALHA        ASSUNTO  VARCHAR2(100)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCMENSAGEMLOGFALHA       MENSAGEM VARCHAR2(4000)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     DTEXCLUSAO           DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCMENSAGEMLOGFALHA       EXCLUIDO    VARCHAR2(1)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCMENSAGEMLOGFALHA CODIGO_ASSUNTO   VARCHAR2(40)                                 Armazena o código do assunto. Este código é uma forma de categoriazar as mensagens.            OPERACIONAL                        —
PCMENSAGEMLOGFALHA      LITERAL_1  VARCHAR2(200)         Este campo é destinado a armazenar informações literarias (filial, numlote, subcategoria do assunto, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA      LITERAL_2  VARCHAR2(200)         Este campo é destinado a armazenar informações literarias (filial, numlote, subcategoria do assunto, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA      LITERAL_3  VARCHAR2(200)         Este campo é destinado a armazenar informações literarias (filial, numlote, subcategoria do assunto, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     NUMERICO_1   NUMBER(30,0) Este campo é destinado a armazenar informações numerica (codprod, qtde movimentada, qtde de produtos ativos, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     NUMERICO_2   NUMBER(30,0) Este campo é destinado a armazenar informações numerica (codprod, qtde movimentada, qtde de produtos ativos, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     NUMERICO_3   NUMBER(30,0) Este campo é destinado a armazenar informações numerica (codprod, qtde movimentada, qtde de produtos ativos, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     NUMERICO_4   NUMBER(30,0) Este campo é destinado a armazenar informações numerica (codprod, qtde movimentada, qtde de produtos ativos, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     NUMERICO_5   NUMBER(30,0) Este campo é destinado a armazenar informações numerica (codprod, qtde movimentada, qtde de produtos ativos, etc..)            OPERACIONAL                        —
PCMENSAGEMLOGFALHA     NUMERICO_6   NUMBER(30,0) Este campo é destinado a armazenar informações numerica (codprod, qtde movimentada, qtde de produtos ativos, etc..)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*