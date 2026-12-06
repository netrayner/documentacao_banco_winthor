# 📊 Tabela: PCDISPROTA

### Estrutura de Colunas e Restrições

    Tabela       Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDISPROTA      CODDISP  NUMBER(5,0) Código de disponibilidade de rota.            OPERACIONAL                        —
PCDISPROTA      CODROTA  NUMBER(4,0)                    Código da rota.            OPERACIONAL                        —
PCDISPROTA    CODFILIAL  VARCHAR2(2)                  Código da filial.            OPERACIONAL                        —
PCDISPROTA TURNOENTREGA  VARCHAR2(5)                Turno para entrega.            OPERACIONAL                        —
PCDISPROTA   CAPACIDADE NUMBER(18,3)                Capacidade da rota.            OPERACIONAL                        —
PCDISPROTA         DATA         DATE                   Data de entrega.            OPERACIONAL                        —
PCDISPROTA DIASROTADISP  NUMBER(3,0)                     DIAS ROTA DISP            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*