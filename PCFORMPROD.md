# 📊 Tabela: PCFORMPROD

### Estrutura de Colunas e Restrições

    Tabela               Coluna Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMPROD          CODPRODACAB  NUMBER(6,0)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD            CODPRODMP  NUMBER(6,0)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD           QTPRODACAB NUMBER(12,6)                                           Descricao coluna QTPRODACAB            OPERACIONAL                        —
PCFORMPROD             QTPRODMP NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD              CODOPER  VARCHAR2(1)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD         ACEITAFRACAO  VARCHAR2(1)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD         BAIXAESTOQUE  VARCHAR2(1)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD            CODFILIAL  VARCHAR2(2)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD         GERAETIQUETA  VARCHAR2(1)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD              QTRENDA NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD         CUSTOPRODUTO NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD              CUSTOKG NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD              CUSTOMP NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD          QTDEMPPORKG NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD           CUSTOPORKG NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD           QTMPBAIXAR NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD           QTPRODUCAO NUMBER(12,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD      VLCUSTOMONTAGEM NUMBER(10,6)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD      PERCPRODACABADO NUMBER(12,4)                   Percentual representativo do produto na formulação.            OPERACIONAL                        —
PCFORMPROD PERCVALORPRODACABADO NUMBER(12,4)                                          Percentual financeiro do PA.            OPERACIONAL                        —
PCFORMPROD        CODAUXILIARMP NUMBER(20,0) Código auxiliar da embalagem que compõe a fórmula de uma cesta ou kit            OPERACIONAL                        —
PCFORMPROD            KITABERTO  VARCHAR2(1)                              Indica se a cesta básica é um kit aberto            OPERACIONAL                        —
PCFORMPROD           DTMXSALTER         DATE                                                                   Sem descrição            OPERACIONAL                        —
PCFORMPROD           DTCADASTRO         DATE                                                      DATA DO CADASTRO            OPERACIONAL                        —
PCFORMPROD           DTULTALTER         DATE                                                     DATA DE ALTERACAO            OPERACIONAL                        —
PCFORMPROD      DTULTALTERPRECO         DATE                                                  DATA ALTERACAO PRECO            OPERACIONAL                        —
PCFORMPROD  CODFILIALINTEGRACAO  NUMBER(3,0)                                        Código da Filial de Integração            OPERACIONAL                        —
PCFORMPROD            DTALTERC5 TIMESTAMP(6)                                            Data alteração do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*