# 📊 Tabela: PCMOVESTCLIPREFAT

### Estrutura de Colunas e Restrições

           Tabela                 Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVESTCLIPREFAT                 CODCLI  NUMBER(6,0)                       Código Cliente            OPERACIONAL                        —
PCMOVESTCLIPREFAT              CODFILIAL  VARCHAR2(2)                        Código Filial            OPERACIONAL                        —
PCMOVESTCLIPREFAT        CODGENEROFISCAL  NUMBER(6,0)                 Código genero fiscal            OPERACIONAL                        —
PCMOVESTCLIPREFAT             CODINTERNO VARCHAR2(20)            Código Interno do Produto            OPERACIONAL                        —
PCMOVESTCLIPREFAT                CODOPER  VARCHAR2(1)                   Código da operação            OPERACIONAL                        —
PCMOVESTCLIPREFAT                CODPROD  NUMBER(6,0)                       Código Produto            OPERACIONAL                        —
PCMOVESTCLIPREFAT              CUSTOCONT NUMBER(18,6)                       Custo Contábíl            OPERACIONAL                        —
PCMOVESTCLIPREFAT             CUSTODOLAR NUMBER(18,6)                       Custo do dólar            OPERACIONAL                        —
PCMOVESTCLIPREFAT               CUSTOFIN NUMBER(18,6)                     Custo financeiro            OPERACIONAL                        —
PCMOVESTCLIPREFAT              CUSTOREAL NUMBER(18,6)                           Custo Real            OPERACIONAL                        —
PCMOVESTCLIPREFAT         CUSTOREALSEMST NUMBER(18,6)                  Custo real sem o ST            OPERACIONAL                        —
PCMOVESTCLIPREFAT               CUSTOREP NUMBER(18,6)                   Custo de reposição            OPERACIONAL                        —
PCMOVESTCLIPREFAT            CUSTOULTENT NUMBER(18,6)              Custo da Última Entrada            OPERACIONAL                        —
PCMOVESTCLIPREFAT              DESCRICAO VARCHAR2(40)                 Descrição do Produto            OPERACIONAL                        —
PCMOVESTCLIPREFAT                  DTMOV         DATE                    Data Movimentação            OPERACIONAL                        —
PCMOVESTCLIPREFAT               DTMOVLOG         DATE                   Data movimento Log            OPERACIONAL                        —
PCMOVESTCLIPREFAT                     DV  NUMBER(1,0)                   Digito Verificador            OPERACIONAL                        —
PCMOVESTCLIPREFAT              EMBALAGEM VARCHAR2(12)                            Embalagem            OPERACIONAL                        —
PCMOVESTCLIPREFAT                    NBM VARCHAR2(15)                       Informação NBM            OPERACIONAL                        —
PCMOVESTCLIPREFAT                NUMNOTA NUMBER(10,0)                       Número da Nota            OPERACIONAL                        —
PCMOVESTCLIPREFAT            NUMTRANSENT NUMBER(10,0)          Número Transação de Entrada            OPERACIONAL                        —
PCMOVESTCLIPREFAT          NUMTRANSVENDA NUMBER(10,0)            Número Transação de Saída            OPERACIONAL                        —
PCMOVESTCLIPREFAT              PERCOFINS NUMBER(12,4)                          % do COFINS            OPERACIONAL                        —
PCMOVESTCLIPREFAT                 PERICM NUMBER(10,2)                            % do ICMS            OPERACIONAL                        —
PCMOVESTCLIPREFAT                 PERPIS NUMBER(12,4)                             % do PIS            OPERACIONAL                        —
PCMOVESTCLIPREFAT        PISCOFINSRETIDO  VARCHAR2(1) Informa se o PIS e COFINS foi retido            OPERACIONAL                        —
PCMOVESTCLIPREFAT                     QT NUMBER(18,6)                           Quantidade            OPERACIONAL                        —
PCMOVESTCLIPREFAT              SITTRIBUT  VARCHAR2(3)                  Situaçao Tributária            OPERACIONAL                        —
PCMOVESTCLIPREFAT               TIPOMERC  VARCHAR2(2)                   Tipo da Mercadoria            OPERACIONAL                        —
PCMOVESTCLIPREFAT          TIPOMERCDEPTO  VARCHAR2(2)     Tipo mercadoria por departamento            OPERACIONAL                        —
PCMOVESTCLIPREFAT                UNIDADE  VARCHAR2(2)                   Unidade do Produto            OPERACIONAL                        —
PCMOVESTCLIPREFAT            VALORULTENT NUMBER(18,6)              Valor da Última Entrada            OPERACIONAL                        —
PCMOVESTCLIPREFAT DATACONSOLIDACAOPREFAT         DATE    Data Consolidação Pré Faturamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*