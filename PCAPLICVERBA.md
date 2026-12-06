# 📊 Tabela: PCAPLICVERBA

### Estrutura de Colunas e Restrições

      Tabela         Coluna Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPLICVERBA       NUMAPLIC  NUMBER(8,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBA      CODFILIAL  VARCHAR2(2)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA       NUMVERBA  NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA        DTAPLIC         DATE                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA       CODCONTA NUMBER(10,0)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA        VLAPLIC NUMBER(14,6)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA   REBAIXACUSTO  VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA           OBS1 VARCHAR2(40)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA           OBS2 VARCHAR2(40)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA CODFUNCREBAIXA  NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA CODFUNCESTORNO  NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA      DTESTORNO         DATE                                                Sem descrição            OPERACIONAL                        —
PCAPLICVERBA     ROTINALANC  NUMBER(6,0)                     Indica a rotina de lançamento.            OPERACIONAL                        —
PCAPLICVERBA     DTCADASTRO         DATE                        Indica a data de casdastro.            OPERACIONAL                        —
PCAPLICVERBA    NUMTRANSENT NUMBER(10,0)                    Número de transação de entrada.            OPERACIONAL                        —
PCAPLICVERBA        NUMVIAS  NUMBER(2,0) Número de vias de impressao da aplicação de verba.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*