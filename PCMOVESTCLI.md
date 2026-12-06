# 📊 Tabela: PCMOVESTCLI

### Estrutura de Colunas e Restrições

     Tabela                 Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVESTCLI                CODPROD  NUMBER(6,0)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI                 CODCLI  NUMBER(6,0)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI                  DTMOV         DATE                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI                CODOPER  VARCHAR2(1)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI                     QT NUMBER(18,6)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI                NUMNOTA NUMBER(10,0)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI            NUMTRANSENT NUMBER(10,0)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI          NUMTRANSVENDA NUMBER(10,0)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI               DTMOVLOG         DATE                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI               CUSTOFIN NUMBER(18,6)                  Custo Financeiro            OPERACIONAL                        —
PCMOVESTCLI                 PERPIS NUMBER(12,4)                          % do PIS            OPERACIONAL                        —
PCMOVESTCLI              PERCOFINS NUMBER(12,4)                       % do COFINS            OPERACIONAL                        —
PCMOVESTCLI              CUSTOCONT NUMBER(18,6)                    Custo Contábíl            OPERACIONAL                        —
PCMOVESTCLI              CUSTOREAL NUMBER(18,6)                        Custo Real            OPERACIONAL                        —
PCMOVESTCLI               CUSTOREP NUMBER(18,6)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI            CUSTOULTENT NUMBER(18,6)           Custo da Última Entrada            OPERACIONAL                        —
PCMOVESTCLI            VALORULTENT NUMBER(18,6)           Valor da Última Entrada            OPERACIONAL                        —
PCMOVESTCLI             CUSTODOLAR NUMBER(18,6)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI         CUSTOREALSEMST NUMBER(18,6)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI              CODFILIAL  VARCHAR2(2)                     Código Filial            OPERACIONAL                        —
PCMOVESTCLI             CODINTERNO VARCHAR2(20)         Código Interno do Produto            OPERACIONAL                        —
PCMOVESTCLI              DESCRICAO VARCHAR2(40)              Descrição do Produto            OPERACIONAL                        —
PCMOVESTCLI              EMBALAGEM VARCHAR2(12)                         Embalagem            OPERACIONAL                        —
PCMOVESTCLI          TIPOMERCDEPTO  VARCHAR2(2)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI               TIPOMERC  VARCHAR2(2)                Tipo da Mercadoria            OPERACIONAL                        —
PCMOVESTCLI              SITTRIBUT  VARCHAR2(3)               Situaçao Tributária            OPERACIONAL                        —
PCMOVESTCLI        CODGENEROFISCAL  NUMBER(6,0)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI                    NBM VARCHAR2(15)                               NBM            OPERACIONAL                        —
PCMOVESTCLI                UNIDADE  VARCHAR2(2)                Unidade do Produto            OPERACIONAL                        —
PCMOVESTCLI                     DV  NUMBER(1,0)                Digito Verificador            OPERACIONAL                        —
PCMOVESTCLI                 PERICM NUMBER(10,2)                         % do ICMS            OPERACIONAL                        —
PCMOVESTCLI        PISCOFINSRETIDO  VARCHAR2(1)                               Sem descrição            OPERACIONAL                        —
PCMOVESTCLI DATACONSOLIDACAOPREFAT         DATE Data consolidação Pré-Faturamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*