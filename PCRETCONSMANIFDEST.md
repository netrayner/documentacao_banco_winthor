# 📊 Tabela: PCRETCONSMANIFDEST

### Estrutura de Colunas e Restrições

            Tabela         Coluna   Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRETCONSMANIFDEST         CODIGO   NUMBER(10,0)                                               Código    CHAVE PRIMÁRIA (PK)                        —
PCRETCONSMANIFDEST      CODFILIAL    VARCHAR2(2)                                     Código da Filial            OPERACIONAL                        —
PCRETCONSMANIFDEST        NUMNOTA   NUMBER(10,0)                                       Número da Nota            OPERACIONAL                        —
PCRETCONSMANIFDEST       CHAVENFE   VARCHAR2(44)                                            Chave Nfe            OPERACIONAL                        —
PCRETCONSMANIFDEST            NSU   NUMBER(15,0)                                                  NSU            OPERACIONAL                        —
PCRETCONSMANIFDEST DATAREQUISICAO           DATE                           Daata e Hora da requisição            OPERACIONAL                        —
PCRETCONSMANIFDEST       AMBIENTE    VARCHAR2(1)                                         Ambiente Nfe            OPERACIONAL                        —
PCRETCONSMANIFDEST    SITUACAONFE   NUMBER(10,0)                                         Situação NFe            OPERACIONAL                        —
PCRETCONSMANIFDEST         IDLOTE   NUMBER(10,0)                                              Id Lote            OPERACIONAL                        —
PCRETCONSMANIFDEST      DESCRICAO VARCHAR2(1000) Mensagem / descrição da situação da consulta da nota            OPERACIONAL                        —
PCRETCONSMANIFDEST     XMLRETORNO           CLOB                   Contém o XML retornado pela SEFAZ.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*