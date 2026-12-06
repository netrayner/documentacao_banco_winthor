# 📊 Tabela: PCLOGCFAT

### Estrutura de Colunas e Restrições

   Tabela        Coluna   Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCFAT      ENTIDADE    VARCHAR2(1)                    Entidade            OPERACIONAL                        —
PCLOGCFAT IDENTIFICADOR   NUMBER(22,0)               Identificador            OPERACIONAL                        —
PCLOGCFAT          TIPO    VARCHAR2(1)                        Tipo            OPERACIONAL                        —
PCLOGCFAT      MENSAGEM           CLOB                    Mensagem            OPERACIONAL                        —
PCLOGCFAT          DATA           DATE                        Data            OPERACIONAL                        —
PCLOGCFAT        NUMCAR    NUMBER(8,0)      Número do Carregamento            OPERACIONAL                        —
PCLOGCFAT        NUMPED   NUMBER(10,0)            Número do Pedido            OPERACIONAL                        —
PCLOGCFAT    OBSERVAÇÃO VARCHAR2(4000)       Observações do Evento            OPERACIONAL                        —
PCLOGCFAT     MATRICULA    NUMBER(8,0)        Matrícula do Usuário            OPERACIONAL                        —
PCLOGCFAT NUMTRANSVENDA   NUMBER(10,0)   Numero Transação de Venda            OPERACIONAL                        —
PCLOGCFAT   NUMTRANSENT   NUMBER(10,0) Numero Transação de Entrada            OPERACIONAL                        —
PCLOGCFAT      DETALHES           CLOB          Detalhes do Evento            OPERACIONAL                        —
PCLOGCFAT    OBSERVACAO VARCHAR2(4000)       Observações do Evento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*