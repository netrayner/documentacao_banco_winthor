# 📊 Tabela: PCHISTMOVESTCLI

### Estrutura de Colunas e Restrições

         Tabela          Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTMOVESTCLI       CODFILIAL  VARCHAR2(2)                  Código Filial            OPERACIONAL                        —
PCHISTMOVESTCLI      CODINTERNO VARCHAR2(20)      Código Interno do Produto            OPERACIONAL                        —
PCHISTMOVESTCLI       DESCRICAO VARCHAR2(40)           Descrição do Produto            OPERACIONAL                        —
PCHISTMOVESTCLI       EMBALAGEM VARCHAR2(12)                      Embalagem            OPERACIONAL                        —
PCHISTMOVESTCLI        TIPOMERC  VARCHAR2(2)             Tipo da Mercadoria            OPERACIONAL                        —
PCHISTMOVESTCLI       SITTRIBUT  VARCHAR2(3)            Situaçao Tributária            OPERACIONAL                        —
PCHISTMOVESTCLI             NBM VARCHAR2(15)                            NBM            OPERACIONAL                        —
PCHISTMOVESTCLI         UNIDADE  VARCHAR2(2)             Unidade do Produto            OPERACIONAL                        —
PCHISTMOVESTCLI              DV  NUMBER(1,0)             Digito Verificador            OPERACIONAL                        —
PCHISTMOVESTCLI          PERICM NUMBER(10,2)                      % do ICMS            OPERACIONAL                        —
PCHISTMOVESTCLI          PERPIS NUMBER(12,4)                       % do PIS            OPERACIONAL                        —
PCHISTMOVESTCLI       PERCOFINS NUMBER(12,4)                    % do COFINS            OPERACIONAL                        —
PCHISTMOVESTCLI       CUSTOCONT NUMBER(18,6)                 Custo Contábíl            OPERACIONAL                        —
PCHISTMOVESTCLI         CODPROD  NUMBER(6,0)              Código do produto            OPERACIONAL                        —
PCHISTMOVESTCLI          CODCLI  NUMBER(6,0)              Codigo do cliente            OPERACIONAL                        —
PCHISTMOVESTCLI           DTMOV         DATE           Data da movimentação            OPERACIONAL                        —
PCHISTMOVESTCLI         CODOPER  VARCHAR2(1)             Codigo do operação            OPERACIONAL                        —
PCHISTMOVESTCLI              QT NUMBER(18,6)                     Quantidade            OPERACIONAL                        —
PCHISTMOVESTCLI         NUMNOTA NUMBER(10,0)                 Numero da nota            OPERACIONAL                        —
PCHISTMOVESTCLI     NUMTRANSENT NUMBER(10,0) Numero de transação de entrada            OPERACIONAL                        —
PCHISTMOVESTCLI   NUMTRANSVENDA NUMBER(10,0)   Numero de transação de venda            OPERACIONAL                        —
PCHISTMOVESTCLI        DTMOVLOG         DATE    Data de movimentação de log            OPERACIONAL                        —
PCHISTMOVESTCLI        CUSTOFIN NUMBER(18,6)               Custo Financeiro            OPERACIONAL                        —
PCHISTMOVESTCLI       CUSTOREAL NUMBER(18,6)                     Custo Real            OPERACIONAL                        —
PCHISTMOVESTCLI        CUSTOREP NUMBER(18,6)                      Custo rep            OPERACIONAL                        —
PCHISTMOVESTCLI     CUSTOULTENT NUMBER(18,6)        Custo da Última Entrada            OPERACIONAL                        —
PCHISTMOVESTCLI     VALORULTENT NUMBER(18,6)        Valor da Última Entrada            OPERACIONAL                        —
PCHISTMOVESTCLI   TIPOMERCDEPTO  VARCHAR2(2)   Tipo mercadoria departamento            OPERACIONAL                        —
PCHISTMOVESTCLI CODGENEROFISCAL  NUMBER(6,0)           Codigo genero fiscal            OPERACIONAL                        —
PCHISTMOVESTCLI PISCOFINSRETIDO  VARCHAR2(1)              Pis cofins retido            OPERACIONAL                        —
PCHISTMOVESTCLI      CUSTODOLAR NUMBER(18,6)                    Custo Dolar            OPERACIONAL                        —
PCHISTMOVESTCLI  CUSTOREALSEMST NUMBER(18,6)              Custo real sem st            OPERACIONAL                        —
PCHISTMOVESTCLI       DTGERACAO         DATE                Data da geração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*