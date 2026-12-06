# 📊 Tabela: PCCADIMPRESSAO

### Estrutura de Colunas e Restrições

        Tabela            Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCADIMPRESSAO            CODIMP   NUMBER(6,0)                CÓD. CADASTRO DE IMPRESSAO            OPERACIONAL                        —
PCCADIMPRESSAO         CODFILIAL   VARCHAR2(2)                            CÓD. DA FILIAL            OPERACIONAL                        —
PCCADIMPRESSAO          CODDEPTO   NUMBER(6,0)                      CÓD. DO DEPARTAMENTO            OPERACIONAL                        —
PCCADIMPRESSAO            CODSEC   NUMBER(6,0)                                CÓD. SEÇÃO            OPERACIONAL                        —
PCCADIMPRESSAO      CODCATEGORIA   NUMBER(6,0)                            CÓD. CATEGORIA            OPERACIONAL                        —
PCCADIMPRESSAO   CODSUBCATEGORIA   NUMBER(6,0)                         CÓD. SUBCATEGORIA            OPERACIONAL                        —
PCCADIMPRESSAO           CODPROD   NUMBER(6,0)                              CÓD. PRODUTO            OPERACIONAL                        —
PCCADIMPRESSAO            STATUS   VARCHAR2(1)                          STATUS IMPRESSÃO            OPERACIONAL                        —
PCCADIMPRESSAO CODFUNCINATIVACAO   NUMBER(6,0)                     CÓD. FUNC. INATIVAÇÃO            OPERACIONAL                        —
PCCADIMPRESSAO      DTINATIVACAO          DATE                           DATA INATIVAÇÃO            OPERACIONAL                        —
PCCADIMPRESSAO  MOTIVOINATIVACAO  VARCHAR2(90)                         MOTIVO INATIVAÇÃO            OPERACIONAL                        —
PCCADIMPRESSAO       CODAUXILIAR  NUMBER(20,0)                            CÓD. EMBALAGEM            OPERACIONAL                        —
PCCADIMPRESSAO        IMPRESSORA VARCHAR2(150)                      DESCRIÇÃO IMPRESSORA            OPERACIONAL                        —
PCCADIMPRESSAO     IMPRESSORAANT VARCHAR2(150)                       Impressora Anterior            OPERACIONAL                        —
PCCADIMPRESSAO               RUA   NUMBER(4,0)      Rua para qual se define a impressão.            OPERACIONAL                        —
PCCADIMPRESSAO            MODULO   NUMBER(2,0)   Módulo para qual se define a impressão.            OPERACIONAL                        —
PCCADIMPRESSAO       CODDEPOSITO  NUMBER(10,0) Depósito para qual se define a impressão.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*