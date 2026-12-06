# 📊 Tabela: PCDSLREMVARIAVELI

### Estrutura de Colunas e Restrições

           Tabela        Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDSLREMVARIAVELI    IDAPURACAO  NUMBER(8,0) Identificação apuração remuneração variável. CHAVE ESTRANGEIRA (FK)          PCDSLREMVARIAVELC
PCDSLREMVARIAVELI       CODUSUR  NUMBER(4,0)                               Código do RCA.            OPERACIONAL                        —
PCDSLREMVARIAVELI   VLVENDAPREV NUMBER(18,4)                            Meta valor venda.            OPERACIONAL                        —
PCDSLREMVARIAVELI    VLFATURADO NUMBER(18,4)                    Realizado valor faturado.            OPERACIONAL                        —
PCDSLREMVARIAVELI        PREMIO NUMBER(18,4)                             Valor do prêmio.            OPERACIONAL                        —
PCDSLREMVARIAVELI  TIPOAPURACAO  NUMBER(1,0)                               Tipo apuração.            OPERACIONAL                        —
PCDSLREMVARIAVELI     CODFORNEC  NUMBER(6,0)                        Código do fornecedor.            OPERACIONAL                        —
PCDSLREMVARIAVELI       MIXPREV  NUMBER(6,0)                                    Meta mix.            OPERACIONAL                        —
PCDSLREMVARIAVELI      QTPONTOS  NUMBER(8,2)                        Quantidade de pontos.            OPERACIONAL                        —
PCDSLREMVARIAVELI        CLIPOS  NUMBER(6,0)              Realizado clientes positivados.            OPERACIONAL                        —
PCDSLREMVARIAVELI    CLIPOSPREV  NUMBER(6,0)                   Meta clientes positivados.            OPERACIONAL                        —
PCDSLREMVARIAVELI VLMINVENDAPOS  NUMBER(8,0)   Meta valor mínimo da venda para positivar.            OPERACIONAL                        —
PCDSLREMVARIAVELI       CONTMIX  NUMBER(6,0)                                Contagem mix.            OPERACIONAL                        —
PCDSLREMVARIAVELI      CODLINHA  NUMBER(6,0)                     Código linha de produto.            OPERACIONAL                        —
PCDSLREMVARIAVELI       CODPROD  NUMBER(6,0)                           Código do produto.            OPERACIONAL                        —
PCDSLREMVARIAVELI       CODRAMO  NUMBER(6,0)                    Código ramo de atividade.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*