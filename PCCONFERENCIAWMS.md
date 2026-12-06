# 📊 Tabela: PCCONFERENCIAWMS

### Estrutura de Colunas e Restrições

          Tabela          Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFERENCIAWMS          NUMSEQ NUMBER(10,0)                      Indica o número de sequencia    CHAVE PRIMÁRIA (PK)                        —
PCCONFERENCIAWMS           NUMOS NUMBER(10,0)                          Indicaa ordem de serviço            OPERACIONAL                        —
PCCONFERENCIAWMS     NUMTRANSWMS NUMBER(10,0)                            Indica a transação WMS            OPERACIONAL                        —
PCCONFERENCIAWMS         CODPROD  NUMBER(6,0)                        Indica o código do Produto            OPERACIONAL                        —
PCCONFERENCIAWMS              QT NUMBER(20,8)                               Indica a quantidade            OPERACIONAL                        —
PCCONFERENCIAWMS     QTCONFERIDA NUMBER(20,8)                     Indica a quantidade conferida            OPERACIONAL                        —
PCCONFERENCIAWMS TIPOCONFERENCIA  VARCHAR2(2)                      Indica o tipo de conferencia            OPERACIONAL                        —
PCCONFERENCIAWMS        DTINICIO         DATE                              Indica a data Inicio            OPERACIONAL                        —
PCCONFERENCIAWMS           DTFIM         DATE                               Indica a data final            OPERACIONAL                        —
PCCONFERENCIAWMS     CODFUNCCONF  NUMBER(8,0)                    Indica o codigo do funcionário            OPERACIONAL                        —
PCCONFERENCIAWMS          NUMCAR  NUMBER(8,0)                   Indica o numero do carregamento            OPERACIONAL                        —
PCCONFERENCIAWMS          NUMPED NUMBER(10,0)                         Indica o numero do pedido            OPERACIONAL                        —
PCCONFERENCIAWMS        SEMAFORO  NUMBER(1,0)              Indica a identificação de integração            OPERACIONAL                        —
PCCONFERENCIAWMS       CODROTINA  NUMBER(6,0)                        Indica o código da rotina.            OPERACIONAL                        —
PCCONFERENCIAWMS      CODDISTRIB  VARCHAR2(4) Código da distribuição do carregamento conferido.            OPERACIONAL                        —
PCCONFERENCIAWMS   NUMTRANSVENDA NUMBER(10,0)                      Número da transação de venda            OPERACIONAL                        —
PCCONFERENCIAWMS          NUMVOL  NUMBER(6,0)                                  Número da volume            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*