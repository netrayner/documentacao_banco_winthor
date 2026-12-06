# 📊 Tabela: PCSUGESTAOREPOSICAOMEDFTA

### Estrutura de Colunas e Restrições

                   Tabela                 Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUGESTAOREPOSICAOMEDFTA         NUMSUGESTAOREP  NUMBER(12,0)                  Número da Sugestão    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDFTA               SEQFALTA   NUMBER(9,0)                          Seq. Falta    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOREPOSICAOMEDFTA         CODFILIALFALTA   VARCHAR2(2) Código da Filial onde ocorreu Falta            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA           CODPRODFALTA   NUMBER(6,0)                Código Produto Falta            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA              CODFORNEC   NUMBER(6,0)                   Código Fornecedor            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA                 CODCLI   NUMBER(6,0)                   Código do Cliente            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA                QTFALTA  NUMBER(22,6)                         Qtde. Falta            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA            CODFILIAL_O   VARCHAR2(2)                Código Filial Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA              CODPROD_O   NUMBER(6,0)               Código Produto Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA              QTFALTA_O  NUMBER(22,6)                  Qtde. Falta Origem            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA            CODFILIAL_D   VARCHAR2(2)               Código Filial Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA              CODPROD_D   NUMBER(6,0)                  Cód. Prod. Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA              QTFALTA_D  NUMBER(22,6)                 Qtde. Falta Destino            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA                 NUMPED  NUMBER(11,0)                       Número Pedido            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA                  QTPED  NUMBER(22,6)                        Qtde. Pedido            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA               PRECOPED  NUMBER(22,6)                        Preço Pedido            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA            NUMSUGESTAO  NUMBER(10,0)              Número Sugestão Compra            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA               DTGERPED          DATE                 Data Geração Pedido            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA        REJEICAOINICIAL   VARCHAR2(1)                       Flag Rejeição            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA     OBSERVACAOREJEICAO VARCHAR2(240)                 Observação Rejeição            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA    CODFORNECPRIORIDADE   NUMBER(6,0)        Código Fornecedor Prioridade            OPERACIONAL                        —
PCSUGESTAOREPOSICAOMEDFTA TIPO_SUG_COMPRA_TRANSF   VARCHAR2(1)     Tipo Sugestão Compra ou Transf.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*