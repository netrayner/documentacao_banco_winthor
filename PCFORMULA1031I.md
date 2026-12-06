# 📊 Tabela: PCFORMULA1031I

### Estrutura de Colunas e Restrições

        Tabela     Coluna Tipo/Tamanho                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMULA1031I CODFORMULA  NUMBER(4,0)                                                                      Código da fórmula            OPERACIONAL                        —
PCFORMULA1031I  TIPOVALOR  VARCHAR2(2) Tipo do valor que está sendo armazenado (CF - CFOP / NC - NCM / CE - CEST / IC - ICMS)            OPERACIONAL                        —
PCFORMULA1031I      VALOR VARCHAR2(15)                                                                       Valor armazenado            OPERACIONAL                        —
PCFORMULA1031I RESTRINGIR  VARCHAR2(1)                                             Identifica se o valor deve ser restringido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*