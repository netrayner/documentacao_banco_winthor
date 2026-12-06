# 📊 Tabela: PCBAIXACARTAOC

### Estrutura de Colunas e Restrições

        Tabela            Coluna   Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBAIXACARTAOC    CODBAIXACARTAO   NUMBER(10,0)                             Código da baixa    CHAVE PRIMÁRIA (PK)                        —
PCBAIXACARTAOC         CODFILIAL    VARCHAR2(2)                            Código da filial            OPERACIONAL                        —
PCBAIXACARTAOC          CODBANCO    NUMBER(4,0)                             Código do banco            OPERACIONAL                        —
PCBAIXACARTAOC          CODMOEDA    VARCHAR2(4)                             Código da moeda            OPERACIONAL                        —
PCBAIXACARTAOC        NOMELAYOUT  VARCHAR2(100)                           Nome Layout baixa            OPERACIONAL                        —
PCBAIXACARTAOC    DATAIMPORTACAO           DATE               Data da importação do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC    HORAIMPORTACAO   VARCHAR2(10)               Hora da importação do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC CODUSURIMPORTACAO    NUMBER(8,0) Código do usuário que realizou a importação            OPERACIONAL                        —
PCBAIXACARTAOC         DATABAIXA           DATE                    Data da baixa do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC         HORABAIXA   VARCHAR2(10)                    Hora da baixa do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC      CODUSURBAIXA    NUMBER(8,0)      Código do usuário que realizou a baixa            OPERACIONAL                        —
PCBAIXACARTAOC          NUMTRANS   NUMBER(10,0)              Número da transação na pcprest            OPERACIONAL                        —
PCBAIXACARTAOC     NOMEDOARQUIVO  VARCHAR2(100)                             Nome do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC      BANCOARQUIVO    VARCHAR2(1)    Flag para identificar o banco do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC      TIPOREGISTRO    VARCHAR2(5)                 Tipo de Registro do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC         DTCRIACAO   VARCHAR2(10)                     Data.Criação do Arquivo            OPERACIONAL                        —
PCBAIXACARTAOC         HRCRIACAO   VARCHAR2(10)                  Hora de Criação do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC          DTINICIO   VARCHAR2(10)                         Data Fim do Arquivo            OPERACIONAL                        —
PCBAIXACARTAOC             DTFIM   VARCHAR2(10)                         Data Fim do Arquivo            OPERACIONAL                        —
PCBAIXACARTAOC      VERSAOLAYOUT   VARCHAR2(10)                            Versão do Layout            OPERACIONAL                        —
PCBAIXACARTAOC         CODIDREDE    VARCHAR2(5)                   Cód.Identificação da rede            OPERACIONAL                        —
PCBAIXACARTAOC     NUMSEQARQUIVO   VARCHAR2(16)      Número sequencial de linhas do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC  NUMSEQREGARQUIVO    VARCHAR2(5)     Número sequencial da geração do arquivo            OPERACIONAL                        —
PCBAIXACARTAOC         CODLAYOUT    NUMBER(8,0)                            Códígo do Layout            OPERACIONAL                        —
PCBAIXACARTAOC       ESTABMATRIZ   NUMBER(10,0)            Código do Estabelacimento matriz            OPERACIONAL                        —
PCBAIXACARTAOC EMPRESAADQUIRENTE    VARCHAR2(5)                          Empresa adquirente            OPERACIONAL                        —
PCBAIXACARTAOC          USOCIELO  VARCHAR2(177)                             De uso da cielo            OPERACIONAL                        —
PCBAIXACARTAOC       CAIXAPOSTAL   VARCHAR2(20)                                Caixa Postal            OPERACIONAL                        —
PCBAIXACARTAOC               VAN    VARCHAR2(1)                                         VAN            OPERACIONAL                        —
PCBAIXACARTAOC      OPCAOEXTRATO    VARCHAR2(2) Opção de extrato do arquivo Tipo de Arquivo            OPERACIONAL                        —
PCBAIXACARTAOC             LIVRE VARCHAR2(1000)                                 Texto livre            OPERACIONAL                        —
PCBAIXACARTAOC     TIPOMOVIMENTO   VARCHAR2(50)                 TIPO DE MOVIMENTO OPERADORA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*