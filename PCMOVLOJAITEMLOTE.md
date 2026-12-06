# 📊 Tabela: PCMOVLOJAITEMLOTE

### Estrutura de Colunas e Restrições

           Tabela            Coluna  Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVLOJAITEMLOTE        CODMOVLOJA   NUMBER(6,0)                               Código sequencial    CHAVE PRIMÁRIA (PK)              PCMOVLOJAITEM
PCMOVLOJAITEMLOTE           CODPROD   NUMBER(6,0)                               Código do produto    CHAVE PRIMÁRIA (PK)              PCMOVLOJAITEM
PCMOVLOJAITEMLOTE            NUMSEQ  NUMBER(20,0)                   Número sequência de inclusão.    CHAVE PRIMÁRIA (PK)                        —
PCMOVLOJAITEMLOTE      QTLANCAMENTO  NUMBER(22,6)                        Quantidade do lançamento            OPERACIONAL                        —
PCMOVLOJAITEMLOTE   QTFRENTELOJAANT  NUMBER(22,6)  Quantidade anterior da loja antes da alteração            OPERACIONAL                        —
PCMOVLOJAITEMLOTE QTFRENTELOJAATUAL  NUMBER(22,6)                   Quantidade atualizada da loja            OPERACIONAL                        —
PCMOVLOJAITEMLOTE            MOTIVO VARCHAR2(200)      Motivo de alteração da quantidade aplicada            OPERACIONAL                        —
PCMOVLOJAITEMLOTE         CODFUNCAD   NUMBER(8,0)               Código do funcionário de cadastro            OPERACIONAL                        —
PCMOVLOJAITEMLOTE        DTCADASTRO          DATE                                Data de cadastro            OPERACIONAL                        —
PCMOVLOJAITEMLOTE     NUMTRANSVENDA  NUMBER(10,0)                                Número da venda.            OPERACIONAL                        —
PCMOVLOJAITEMLOTE           NUMLOTE  VARCHAR2(15)                                  Número do lote            OPERACIONAL                        —
PCMOVLOJAITEMLOTE        DTVALIDADE          DATE                        Data de validade do lote            OPERACIONAL                        —
PCMOVLOJAITEMLOTE      DTFABRICACAO          DATE                      Data de fabricação do lote            OPERACIONAL                        —
PCMOVLOJAITEMLOTE      QTREGISTRADA  NUMBER(22,6)      Quantidade registrada da primeira contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE     QTREGISTRADA2  NUMBER(22,6)       Quantidade registrada da segunda contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE     QTREGISTRADA3  NUMBER(22,6)      Quantidade registrada da terceira contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE      CODFUNCCONT1   NUMBER(8,0)      Código do funcionario da primeira contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE      CODFUNCCONT2   NUMBER(8,0)       Código do funcionario da segunda contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE      CODFUNCCONT3   NUMBER(8,0)      Código do funcionario da terceira contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE         DATACONT1          DATE                       Data da primeira contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE         DATACONT2          DATE                        Data da segunda contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE         DATACONT3          DATE                       Data da terceira contagem            OPERACIONAL                        —
PCMOVLOJAITEMLOTE         CANCELADO   VARCHAR2(1)                     Verificar se está cancelado            OPERACIONAL                        —
PCMOVLOJAITEMLOTE          QTCANCEL  NUMBER(22,6)                            Quantidade Cancelada            OPERACIONAL                        —
PCMOVLOJAITEMLOTE       CODAUXILIAR  NUMBER(20,0)                                   Cód. Auxiliar            OPERACIONAL                        —
PCMOVLOJAITEMLOTE       QTDEVOLVIDA  NUMBER(22,6)                 Quantidade devolvida ao estoque            OPERACIONAL                        —
PCMOVLOJAITEMLOTE      CODAGREGACAO  VARCHAR2(20) Responsavel por armazenar o código de agregação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*