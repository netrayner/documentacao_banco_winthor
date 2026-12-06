# 📊 Tabela: PCLOGCONFERENCIAWMS

### Estrutura de Colunas e Restrições

             Tabela      Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCONFERENCIAWMS        DATA         DATE                                         Data do LOG.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS      NUMCAR  NUMBER(8,0)                              Número do Carregamento.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS  NUMSEQCONF NUMBER(20,0)                            Número sequencial do LOG.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS       NUMOS NUMBER(10,0) Número da ordem de serviço que está sendo conferida.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS     CODPROD  NUMBER(6,0)          Código do produto que está sendo conferido.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS          QT NUMBER(20,8)                                Quantidade conferida.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS CODFUNCCONF  NUMBER(8,0)     Código do funcionário que conferiu a mercadoria.            OPERACIONAL                        —
PCLOGCONFERENCIAWMS   CODROTINA  NUMBER(6,0)     Número da rotina que gerou o registro na tabela.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*