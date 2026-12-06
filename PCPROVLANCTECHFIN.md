# 📊 Tabela: PCPROVLANCTECHFIN

### Estrutura de Colunas e Restrições

           Tabela           Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPROVLANCTECHFIN          CLIENTE   NUMBER(6,0)                      Codigo do Cliente            OPERACIONAL                        —
PCPROVLANCTECHFIN          NUMNOTA  NUMBER(10,0)                  Numero da Nota Fiscal            OPERACIONAL                        —
PCPROVLANCTECHFIN    NUMTRANSVENDA  NUMBER(10,0)           Numero da Transacao da Venda            OPERACIONAL                        —
PCPROVLANCTECHFIN         PRESTAPI   VARCHAR2(2)                    Numero da Prestacao            OPERACIONAL                        —
PCPROVLANCTECHFIN           RECNUM   NUMBER(8,0)      Numero de identificacao na PCLANC            OPERACIONAL                        —
PCPROVLANCTECHFIN            VALOR  NUMBER(12,2)                    Valor do Lancamento            OPERACIONAL                        —
PCPROVLANCTECHFIN             TIPO VARCHAR2(100)                     Tipo do Lancamento            OPERACIONAL                        —
PCPROVLANCTECHFIN     DTLANCAMENTO  TIMESTAMP(6)                     Data do Lancamento            OPERACIONAL                        —
PCPROVLANCTECHFIN          DTPAGTO  TIMESTAMP(6)                      Data do Pagamento            OPERACIONAL                        —
PCPROVLANCTECHFIN   TIPOLANCAMENTO VARCHAR2(100)                     Tipo do Lancamento            OPERACIONAL                        —
PCPROVLANCTECHFIN     TABELAORIGEM VARCHAR2(100)                       Tabela de Origem            OPERACIONAL                        —
PCPROVLANCTECHFIN           MOTIVO VARCHAR2(100)                   Motivo do Lancamento            OPERACIONAL                        —
PCPROVLANCTECHFIN            ERPID VARCHAR2(100)             ERPID do Lancamento na API            OPERACIONAL                        —
PCPROVLANCTECHFIN           DTLANC          DATE                     Data do lançamento            OPERACIONAL                        —
PCPROVLANCTECHFIN         CODCONTA  NUMBER(10,0)              Código da conta gerencial            OPERACIONAL                        —
PCPROVLANCTECHFIN        CODFILIAL   VARCHAR2(2)                       Codigo da filial            OPERACIONAL                        —
PCPROVLANCTECHFIN DTEXECUCAOCONCIL  TIMESTAMP(6) Data e hora da execução da conciliação            OPERACIONAL                        —
PCPROVLANCTECHFIN               ID  NUMBER(10,0)                          Identificador    CHAVE PRIMÁRIA (PK)                        —
PCPROVLANCTECHFIN    CONCILIACAOID  NUMBER(10,0)         Identificação da Conciliação\t            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*