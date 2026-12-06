# 📊 Tabela: PCORCAVENDAITRANSF

### Estrutura de Colunas e Restrições

            Tabela              Coluna  Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAVENDAITRANSF             NUMORCA  NUMBER(10,0)                    Número do orçamento de origem            OPERACIONAL                        —
PCORCAVENDAITRANSF             CODPROD   NUMBER(6,0)                    Código do produto transferido            OPERACIONAL                        —
PCORCAVENDAITRANSF              NUMSEQ  NUMBER(20,0)        Número sequencial do produto no orçamento            OPERACIONAL                        —
PCORCAVENDAITRANSF              PVENDA  NUMBER(19,6)                        Preço de venda do produto            OPERACIONAL                        —
PCORCAVENDAITRANSF             PTABELA  NUMBER(19,6)                       Preço de tabela do produto            OPERACIONAL                        —
PCORCAVENDAITRANSF                  QT  NUMBER(26,6)                           Quantidade Transferida            OPERACIONAL                        —
PCORCAVENDAITRANSF         CODAUXILIAR  NUMBER(16,0)                       Código de barra do produto            OPERACIONAL                        —
PCORCAVENDAITRANSF               CODST   NUMBER(4,0)                          Código do ST do produto            OPERACIONAL                        —
PCORCAVENDAITRANSF          DTABERTURA          DATE                         Data de Abertura da mesa            OPERACIONAL                        —
PCORCAVENDAITRANSF        NUMFICHAORIG  NUMBER(10,0)                        Número da ficha de origem            OPERACIONAL                        —
PCORCAVENDAITRANSF        NUMFICHADEST  NUMBER(10,0)                       Número da ficha de destino            OPERACIONAL                        —
PCORCAVENDAITRANSF         NUMORCADEST  NUMBER(10,0)                   Número do orçamento de destino            OPERACIONAL                        —
PCORCAVENDAITRANSF          DATATRANSF          DATE                 Data da transferencia do produto            OPERACIONAL                        —
PCORCAVENDAITRANSF       CODFUNCTRANSF   NUMBER(8,0)              Código do funcionario transferencia            OPERACIONAL                        —
PCORCAVENDAITRANSF  CODSUPERVLIBTRANSF   NUMBER(8,0) Código do supervisor que liberou a transferencia            OPERACIONAL                        —
PCORCAVENDAITRANSF  IMPRIMERESTAURANTE   VARCHAR2(1)                   Imprime produto no restaurante            OPERACIONAL                        —
PCORCAVENDAITRANSF IMPRESSORESTAURANTE   VARCHAR2(1)                  Produto impresso no restaurante            OPERACIONAL                        —
PCORCAVENDAITRANSF     CODGARCOMTRANSF   NUMBER(8,0)   Código do Garçom que solicitou a transferencia            OPERACIONAL                        —
PCORCAVENDAITRANSF           CODFILIAL   VARCHAR2(2)                                 Código da filial            OPERACIONAL                        —
PCORCAVENDAITRANSF              CODIMP   NUMBER(6,0)       Código da impressora que imprime o produto            OPERACIONAL                        —
PCORCAVENDAITRANSF     NUMSEQIMPRESSAO   NUMBER(6,0)        Número sequencial de impressão do produto            OPERACIONAL                        —
PCORCAVENDAITRANSF        MOTIVOTRANSF VARCHAR2(120)                             Motivo transferencia            OPERACIONAL                        —
PCORCAVENDAITRANSF        ROTINATRANSF  VARCHAR2(48)            Rotina que fez o lançamento na tabela            OPERACIONAL                        —
PCORCAVENDAITRANSF          TIPOTRANSF   VARCHAR2(1)           TIpo de transferencia Total ou Parcial            OPERACIONAL                        —
PCORCAVENDAITRANSF    DTENVIOSERVCARGA          DATE           Data de envio para o servidor de carga            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*