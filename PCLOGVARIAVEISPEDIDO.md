# 📊 Tabela: PCLOGVARIAVEISPEDIDO

### Estrutura de Colunas e Restrições

              Tabela        Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGVARIAVEISPEDIDO         DTLOG         DATE            Data do Log            OPERACIONAL                        —
PCLOGVARIAVEISPEDIDO        NUMPED NUMBER(12,0)       Numero do Pedido            OPERACIONAL                        —
PCLOGVARIAVEISPEDIDO        NUMCAR NUMBER(10,0) Numero do Carregamento            OPERACIONAL                        —
PCLOGVARIAVEISPEDIDO NUMTRANSVENDA NUMBER(12,0)    Numero da Transação            OPERACIONAL                        —
PCLOGVARIAVEISPEDIDO    OBSERVACAO         CLOB      Observação do Log            OPERACIONAL                        —
PCLOGVARIAVEISPEDIDO        ROTINA VARCHAR2(30)         Nome da Rotina            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*