# 📊 Tabela: PCHISTCOBI

### Estrutura de Colunas e Restrições

    Tabela        Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTCOBI     NUMREGCOB NUMBER(10,0)         Número do registro de cobrança.            OPERACIONAL                        —
PCHISTCOBI     CODFILIAL  VARCHAR2(2)                       Código da filial.            OPERACIONAL                        —
PCHISTCOBI NUMTRANSVENDA NUMBER(10,0)           Número de transação de venda.            OPERACIONAL                        —
PCHISTCOBI        DUPLIC NUMBER(10,0)                    Número de duplicata.            OPERACIONAL                        —
PCHISTCOBI         PREST  VARCHAR2(2)                                Parcela.            OPERACIONAL                        —
PCHISTCOBI        DTVENC         DATE                     Data de vencimento.            OPERACIONAL                        —
PCHISTCOBI        ATRASO  NUMBER(6,0)                         Dias de atraso.            OPERACIONAL                        —
PCHISTCOBI         VALOR NUMBER(10,2)                        Valor do título.            OPERACIONAL                        —
PCHISTCOBI     VALORPREV NUMBER(10,2)               Valor previsto do título.            OPERACIONAL                        —
PCHISTCOBI        CODCOB  VARCHAR2(4)                     Código de cobrança.            OPERACIONAL                        —
PCHISTCOBI DTPROXCONTATO         DATE                 Data do próximo contato            OPERACIONAL                        —
PCHISTCOBI  CODSTATUSCOB  NUMBER(4,0) indica a situação da cobrança do título            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*