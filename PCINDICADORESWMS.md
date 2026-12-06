# 📊 Tabela: PCINDICADORESWMS

### Estrutura de Colunas e Restrições

          Tabela          Coluna   Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINDICADORESWMS       DESCRICAO  VARCHAR2(100) Descrição do indicador            OPERACIONAL                        —
PCINDICADORESWMS            RUIM   NUMBER(30,0)             Qtde. ruim            OPERACIONAL                        —
PCINDICADORESWMS        RAZOAVEL   NUMBER(30,0)         Qtde. razoavel            OPERACIONAL                        —
PCINDICADORESWMS             BOM   NUMBER(30,0)              Qtde. bom            OPERACIONAL                        —
PCINDICADORESWMS           OTIMO   NUMBER(30,0)            Qtde. otimo            OPERACIONAL                        —
PCINDICADORESWMS HABILITACOCKPIT    VARCHAR2(1)       Habilita cockpit            OPERACIONAL                        —
PCINDICADORESWMS       NUMINVENT VARCHAR2(4000)   Número do inventário            OPERACIONAL                        —
PCINDICADORESWMS      TIPOINVENT    VARCHAR2(1)     Tipo do Inventário            OPERACIONAL                        —
PCINDICADORESWMS       TIPODADOS  VARCHAR2(100)             Tipo dados            OPERACIONAL                        —
PCINDICADORESWMS  NOMECOMPONENTE  VARCHAR2(100)     Nome do componente            OPERACIONAL                        —
PCINDICADORESWMS            META   NUMBER(30,0)                   Meta            OPERACIONAL                        —
PCINDICADORESWMS       ORDENACAO    VARCHAR2(1)             Ordernação            OPERACIONAL                        —
PCINDICADORESWMS         CODFUNC    NUMBER(8,0)  Código do funcionário            OPERACIONAL                        —
PCINDICADORESWMS         PERIODO VARCHAR2(4000)                Período            OPERACIONAL                        —
PCINDICADORESWMS          FILIAL    VARCHAR2(3)    Filial do Indicador            OPERACIONAL                        —
PCINDICADORESWMS      FORNECEDOR VARCHAR2(4000)             Fornecedor            OPERACIONAL                        —
PCINDICADORESWMS      PARAMETROS VARCHAR2(4000)             parametros            OPERACIONAL                        —
PCINDICADORESWMS   VALPARAMETROS VARCHAR2(4000)       valor parametros            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*