# 📊 Tabela: PCCIAPSALDOINICIAL

### Estrutura de Colunas e Restrições

            Tabela                      Coluna Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCIAPSALDOINICIAL                    CODSALDO  NUMBER(6,0)              Indica o código saldo inicial.    CHAVE PRIMÁRIA (PK)                        —
PCCIAPSALDOINICIAL                   CODFILIAL  VARCHAR2(2)                  Indica o código da filial.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                        DATA         DATE                   Indica o data da entrada.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                     NUMNOTA NUMBER(10,0)                    Indica o número da nota.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                     CODPROD  NUMBER(6,0)                 Indica o código do produto.    CHAVE PRIMÁRIA (PK)                        —
PCCIAPSALDOINICIAL                   VLCREDITO NUMBER(12,2)             Indica o valor do crédito CIAP.            OPERACIONAL                        —
PCCIAPSALDOINICIAL               DTTERMINOCIAP         DATE                 Indica a data termino CIAP.            OPERACIONAL                        —
PCCIAPSALDOINICIAL          VLRDEPRECACUMULADA NUMBER(24,2)    Indica o valor da depreciação acumulada.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                 VLRATUALBEM NUMBER(24,2)                Indica o valor atual do bem.            OPERACIONAL                        —
PCCIAPSALDOINICIAL               NUMPATRIMONIO VARCHAR2(20)              Indica o número do patrimonio.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                   DATABAIXA         DATE                     Indica a data da baixa.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                   TIPOBAIXA  VARCHAR2(2)                     Indica o tipo da baixa.            OPERACIONAL                        —
PCCIAPSALDOINICIAL               NUMTRANSVENDA NUMBER(10,0)      Indica o número da transação de venda.            OPERACIONAL                        —
PCCIAPSALDOINICIAL             TAXADEPRECIACAO NUMBER(12,2)               Indica a taxa de depreciação.            OPERACIONAL                        —
PCCIAPSALDOINICIAL              QTDTRANSFERIDA NUMBER(16,4)              Quantidade transferida do bem.            OPERACIONAL                        —
PCCIAPSALDOINICIAL          DATAULTDEPRECIACAO         DATE                 Data da última depreciação.            OPERACIONAL                        —
PCCIAPSALDOINICIAL           CODRESPONSAVELBEM  NUMBER(6,0)                Código responsável pelo bem.            OPERACIONAL                        —
PCCIAPSALDOINICIAL           CODLOCALIZACAOBEM  NUMBER(6,0)                  Código localização do bem.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                   CODFORNEC  NUMBER(6,0)                          Código Fornecedor.            OPERACIONAL                        —
PCCIAPSALDOINICIAL                  TIPOMOVBEM  VARCHAR2(2)                 Tipo de movimentação do bem            OPERACIONAL                        —
PCCIAPSALDOINICIAL             CODBEMPRINCIPAL  NUMBER(6,0)                     Código do bem principal            OPERACIONAL                        —
PCCIAPSALDOINICIAL              VLRBEMRESIDUAL NUMBER(22,2)                              Valor residual            OPERACIONAL                        —
PCCIAPSALDOINICIAL                 VLCORRIGIDO NUMBER(22,2)                      Valor do bem corrigido            OPERACIONAL                        —
PCCIAPSALDOINICIAL              VLCORRIGIDORES NUMBER(22,2)                    Valor residual corrigido            OPERACIONAL                        —
PCCIAPSALDOINICIAL    TAXADEPRECIACAOCORRIGIDO NUMBER(12,2)         Taxa de Depreciação valor corrigido            OPERACIONAL                        —
PCCIAPSALDOINICIAL VLRDEPRECACUMULADACORRIGIDO NUMBER(22,2) Valor da deprec. Acum. Pelo valor corrigido            OPERACIONAL                        —
PCCIAPSALDOINICIAL              VLBEMATRIBUIDO NUMBER(22,2)                      Valor do bem atribuido            OPERACIONAL                        —
PCCIAPSALDOINICIAL             VLRATRIBUIDORES NUMBER(22,2)                    Valor residual atribuido            OPERACIONAL                        —
PCCIAPSALDOINICIAL    TAXADEPRECIACAOATRIBUIDO NUMBER(12,2)         Taxa de Depreciação valor atribuido            OPERACIONAL                        —
PCCIAPSALDOINICIAL VLRDEPRECACUMULADAATRIBUIDO NUMBER(22,2) Valor da deprec. Acum. Pelo valor atribuido            OPERACIONAL                        —
PCCIAPSALDOINICIAL               VLDIFALIQUOTA NUMBER(16,2)               Valor diferencial de aliquota            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*