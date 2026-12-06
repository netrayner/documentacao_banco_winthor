# 📊 Tabela: PCLOGMOVFICHA

### Estrutura de Colunas e Restrições

       Tabela         Coluna Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGMOVFICHA        CODUSUR  NUMBER(8,0) Código do atendente (ou garçom) que auxiliou o cliente da mesa.            OPERACIONAL                        —
PCLOGMOVFICHA      MATRICULA  NUMBER(8,0)                          Matrícula do usuário logado na rotina.            OPERACIONAL                        —
PCLOGMOVFICHA       NUMFICHA NUMBER(10,0)                                                 Número da mesa.            OPERACIONAL                        —
PCLOGMOVFICHA     DTABERTURA         DATE                                Data e hora da abertura da mesa.            OPERACIONAL                        —
PCLOGMOVFICHA     DTGRAVACAO         DATE                                Data e hora da gravação da mesa.            OPERACIONAL                        —
PCLOGMOVFICHA DTCANCELAMENTO         DATE                  Data e hora do cancelamento da edição da mesa.            OPERACIONAL                        —
PCLOGMOVFICHA      CODFILIAL  VARCHAR2(3)                         Código da filial a qual é gerado o log.            OPERACIONAL                        —
PCLOGMOVFICHA        NUMORCA NUMBER(10,0)                                             Número de Orçamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*