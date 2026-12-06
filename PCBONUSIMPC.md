# 📊 Tabela: PCBONUSIMPC

### Estrutura de Colunas e Restrições

     Tabela       Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBONUSIMPC     NUMBONUS  NUMBER(6,0)               Numero do Bonus    CHAVE PRIMÁRIA (PK)                        —
PCBONUSIMPC     QTPEDIDO  NUMBER(6,0)          Quantidade do pedido            OPERACIONAL                        —
PCBONUSIMPC   VALORTOTAL NUMBER(14,2)          Valor Total do Bonus            OPERACIONAL                        —
PCBONUSIMPC    PESOTOTAL NUMBER(14,2)           Peso Total do Bonus            OPERACIONAL                        —
PCBONUSIMPC CODFUNCBONUS  NUMBER(8,0)   Funcionario que Fez o Bonus            OPERACIONAL                        —
PCBONUSIMPC    CODFILIAL  VARCHAR2(2)                        Filial            OPERACIONAL                        —
PCBONUSIMPC   DTMONTAGEM         DATE              Data da Montagem            OPERACIONAL                        —
PCBONUSIMPC   OBSERVACAO VARCHAR2(40)           Observação do bonus            OPERACIONAL                        —
PCBONUSIMPC      EMITIDO  VARCHAR2(1)         Se foi emitido ou não            OPERACIONAL                        —
PCBONUSIMPC     DTCANCEL         DATE Data do Cancelamento do Bonus            OPERACIONAL                        —
PCBONUSIMPC      DTFECHA         DATE   Data do Fechamento do Bonus            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*