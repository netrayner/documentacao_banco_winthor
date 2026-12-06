# 📊 Tabela: PCDADOSXML

### Estrutura de Colunas e Restrições

    Tabela       Coluna  Tipo/Tamanho                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDADOSXML NUMTRANSITEM  NUMBER(18,0)                                            Sequencial da coluna conforme pcmov e pcmovcomple    CHAVE PRIMÁRIA (PK)                        —
PCDADOSXML        VPROD  NUMBER(22,6)                                                   Valor Total Bruto dos Produtos ou Serviços            OPERACIONAL                        —
PCDADOSXML      VUNTRIB NUMBER(22,10)                                                                 Valor Unitário de tributação            OPERACIONAL                        —
PCDADOSXML        VDESC  NUMBER(22,6)                                                                            Valor do Desconto            OPERACIONAL                        —
PCDADOSXML          VBC  NUMBER(22,6)                                                                          Valor da BC do ICMS            OPERACIONAL                        —
PCDADOSXML        VICMS  NUMBER(22,6)                                                                                Valor do ICMS            OPERACIONAL                        —
PCDADOSXML        VBCST  NUMBER(22,6)                                                                       Valor da BC do ICMS ST            OPERACIONAL                        —
PCDADOSXML      VICMSST  NUMBER(22,6)                                                                             Valor do ICMS ST            OPERACIONAL                        —
PCDADOSXML     VICMSDIF  NUMBER(22,6)                                                                       Valor do ICMS diferido            OPERACIONAL                        —
PCDADOSXML         CEAN  VARCHAR2(14)            GTIN (Global Trade Item Number) do produto, antigo código EAN ou código de barras            OPERACIONAL                        —
PCDADOSXML     CEANTRIB  VARCHAR2(14) GTIN (Global Trade Item Number) da unidade tributável, antigo código EAN ou código de barras            OPERACIONAL                        —
PCDADOSXML       VOUTRO  NUMBER(22,6)                                                                   Outras despesas acessórias            OPERACIONAL                        —
PCDADOSXML   VICMSDESON  NUMBER(22,6)                                                                     Valor do ICMS desonerado            OPERACIONAL                        —
PCDADOSXML          VII  NUMBER(22,6)                                                                  Valor Imposto de Importação            OPERACIONAL                        —
PCDADOSXML       VFRETE  NUMBER(22,6)                                                                         Valor Total do Frete            OPERACIONAL                        —
PCDADOSXML         VSEG  NUMBER(22,6)                                                                       Valor Total do Seguro             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*