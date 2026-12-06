# 📊 Tabela: PCPEDCCANCSERV

### Estrutura de Colunas e Restrições

        Tabela        Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDCCANCSERV      NUMCUPOM NUMBER(10,0)              Número do cupom    CHAVE PRIMÁRIA (PK)                        —
PCPEDCCANCSERV NUMSERIEEQUIP VARCHAR2(30)              Número de série    CHAVE PRIMÁRIA (PK)                        —
PCPEDCCANCSERV     CODFILIAL  VARCHAR2(2)             Código da filial            OPERACIONAL                        —
PCPEDCCANCSERV          DATA         DATE                         Data            OPERACIONAL                        —
PCPEDCCANCSERV       CODFUNC NUMBER(10,0)        Código do funcionário            OPERACIONAL                        —
PCPEDCCANCSERV NUMTRANSVENDA NUMBER(10,0) Número da transação de venda            OPERACIONAL                        —
PCPEDCCANCSERV  VENDAFECHADA  VARCHAR2(1)                Venda fechada            OPERACIONAL                        —
PCPEDCCANCSERV        NUMPED NUMBER(10,0)             Número do Pedido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*