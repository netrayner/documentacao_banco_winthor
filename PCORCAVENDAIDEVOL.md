# 📊 Tabela: PCORCAVENDAIDEVOL

### Estrutura de Colunas e Restrições

           Tabela              Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAVENDAIDEVOL             NUMORCA  NUMBER(10,0)                    Número de orçamento            OPERACIONAL                        —
PCORCAVENDAIDEVOL             CODPROD   NUMBER(6,0)                      Código do produto            OPERACIONAL                        —
PCORCAVENDAIDEVOL              NUMSEQ  NUMBER(20,0)                      Número sequêncial            OPERACIONAL                        —
PCORCAVENDAIDEVOL              PVENDA  NUMBER(19,6)                         Preço de Venda            OPERACIONAL                        —
PCORCAVENDAIDEVOL             PTABELA  NUMBER(19,6)                        Preço de Tabela            OPERACIONAL                        —
PCORCAVENDAIDEVOL                  QT  NUMBER(20,6)                   Quantidade Devolvida            OPERACIONAL                        —
PCORCAVENDAIDEVOL         CODAUXILIAR  NUMBER(20,0)                          Código Barras            OPERACIONAL                        —
PCORCAVENDAIDEVOL               CODST   NUMBER(4,0)                           Código do ST            OPERACIONAL                        —
PCORCAVENDAIDEVOL            NUMFICHA  NUMBER(10,0)                        Número da Ficha            OPERACIONAL                        —
PCORCAVENDAIDEVOL           DATADEVOL          DATE                      Data da Devolução            OPERACIONAL                        —
PCORCAVENDAIDEVOL   CODSUPERVLIBDEVOL   NUMBER(8,0)           Cód.Supervisor que autorizou            OPERACIONAL                        —
PCORCAVENDAIDEVOL     CODUSUARIODEVOL   NUMBER(8,0)                  Cód.Usuário Devolução            OPERACIONAL                        —
PCORCAVENDAIDEVOL    CODUSUARIOPEDIDO   NUMBER(8,0)                     Cód.Usuário Pedido            OPERACIONAL                        —
PCORCAVENDAIDEVOL     NUMSEQIMPRESSAO  NUMBER(20,0)            Núm.Sequencial de Impressão            OPERACIONAL                        —
PCORCAVENDAIDEVOL              CODIMP   NUMBER(6,0)                         Cód.Impressora            OPERACIONAL                        —
PCORCAVENDAIDEVOL  IMPRIMERESTAURANTE   VARCHAR2(1)              Deve Imprimir Restaurante            OPERACIONAL                        —
PCORCAVENDAIDEVOL IMPRESSORESTAURANTE   VARCHAR2(1)         Já foi impresso no restaurante            OPERACIONAL                        —
PCORCAVENDAIDEVOL           HISTORICO VARCHAR2(200)                 Histórico da devolução            OPERACIONAL                        —
PCORCAVENDAIDEVOL    DTENVIOSERVCARGA          DATE Data de envio para o servidor de carga            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*