# 📊 Tabela: PCAGENDAPESQUISA

### Estrutura de Colunas e Restrições

          Tabela    Coluna Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAPESQUISA CODAGENDA NUMBER(10,0)                                                        Código da Agenda    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPESQUISA CODFILIAL  VARCHAR2(2)                                                        Código da Filial            OPERACIONAL                        —
PCAGENDAPESQUISA NROSEMANA  NUMBER(1,0)                                                    Nro da semana no mês            OPERACIONAL                        —
PCAGENDAPESQUISA DIASEMANA  NUMBER(1,0)                                                    Nro do dia da semana            OPERACIONAL                        —
PCAGENDAPESQUISA  HRINICIO VARCHAR2(10)                                              Hora de Início da Pesquisa            OPERACIONAL                        —
PCAGENDAPESQUISA     HRFIM VARCHAR2(10)                                             Hora de Termino da Pesquisa            OPERACIONAL                        —
PCAGENDAPESQUISA   QTMESAS  NUMBER(3,0) Quantidade de mesas a serem pesquisadas no intervalo de hora inicio/fim            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*