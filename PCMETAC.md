# 📊 Tabela: PCMETAC

### Estrutura de Colunas e Restrições

 Tabela             Coluna  Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAC             CODIGO   NUMBER(8,0)                 Indica o código da meta mensal.    CHAVE PRIMÁRIA (PK)                        —
PCMETAC           DTINICIO          DATE         Indica a data de início da meta mensal.            OPERACIONAL                        —
PCMETAC              DTFIM          DATE             Indica a data final da meta mensal.            OPERACIONAL                        —
PCMETAC          DESCRICAO  VARCHAR2(40)              Indica a descrição da meta mensal.            OPERACIONAL                        —
PCMETAC      NUMDIASSEMANA   NUMBER(1,0)              Indica o número de dias na semana.            OPERACIONAL                        —
PCMETAC        METODOLOGIA VARCHAR2(500)  Indica a metodologia de aplicação de campanha.            OPERACIONAL                        —
PCMETAC TIPOCALCEFETIVACAO   VARCHAR2(1) Indica o tipo de cálculo de efetivação da meta.            OPERACIONAL                        —
PCMETAC           TIPOMETA   VARCHAR2(2)      Diferencia cada registro pelo tipo de meta            OPERACIONAL                        —
PCMETAC         DTMXSALTER          DATE                                             Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*