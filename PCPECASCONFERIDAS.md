# 📊 Tabela: PCPECASCONFERIDAS

### Estrutura de Colunas e Restrições

           Tabela    Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPECASCONFERIDAS   CODPROD  NUMBER(6,0)          Código produto            OPERACIONAL                        —
PCPECASCONFERIDAS     NUMOS NUMBER(10,0)          Número da O.S.            OPERACIONAL                        —
PCPECASCONFERIDAS      PESO NUMBER(20,8)            Peso da peça            OPERACIONAL                        —
PCPECASCONFERIDAS   USUARIO  NUMBER(8,0)     Usuário de inclusão            OPERACIONAL                        —
PCPECASCONFERIDAS      DATA         DATE      Data incrementação            OPERACIONAL                        —
PCPECASCONFERIDAS    ROTINA VARCHAR2(10)                  Rotina            OPERACIONAL                        —
PCPECASCONFERIDAS   NUMLOTE VARCHAR2(15) Número lote caso exista            OPERACIONAL                        —
PCPECASCONFERIDAS ORDEMLANC  NUMBER(8,0)     Ordem de lançamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*