# 📊 Tabela: PCMOVLOJAITEM

### Estrutura de Colunas e Restrições

       Tabela            Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVLOJAITEM        CODMOVLOJA   NUMBER(6,0)                              Código sequencial    CHAVE PRIMÁRIA (PK)                  PCMOVLOJA
PCMOVLOJAITEM           CODPROD   NUMBER(6,0)                              Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCMOVLOJAITEM      QTLANCAMENTO  NUMBER(22,6)                       Quantidade do lançamento            OPERACIONAL                        —
PCMOVLOJAITEM      QTREGISTRADA  NUMBER(22,6)                           Quantidade efetivada            OPERACIONAL                        —
PCMOVLOJAITEM   QTFRENTELOJAANT  NUMBER(22,6) Quantidade anterior da loja antes da alteração            OPERACIONAL                        —
PCMOVLOJAITEM QTFRENTELOJAATUAL  NUMBER(22,6)                 Quantidade atualizada da loja             OPERACIONAL                        —
PCMOVLOJAITEM            MOTIVO VARCHAR2(200)     Motivo de alteração da quantidade aplicada            OPERACIONAL                        —
PCMOVLOJAITEM         CODFUNCAD   NUMBER(8,0)              Código do funcionário de cadastro            OPERACIONAL                        —
PCMOVLOJAITEM        DTCADASTRO          DATE                               Data de cadastro            OPERACIONAL                        —
PCMOVLOJAITEM     NUMTRANSVENDA  NUMBER(10,0)                               Número da venda.            OPERACIONAL                        —
PCMOVLOJAITEM            NUMSEQ  NUMBER(20,0)                  Número sequência de inclusão.            OPERACIONAL                        —
PCMOVLOJAITEM     QTREGISTRADA2  NUMBER(22,6)      Quantidade registrada da segunda contagem            OPERACIONAL                        —
PCMOVLOJAITEM     QTREGISTRADA3  NUMBER(22,6)     Quantidade registrada da terceira contagem            OPERACIONAL                        —
PCMOVLOJAITEM      CODFUNCCONT1   NUMBER(8,0)     Código do funcionario da primeira contagem            OPERACIONAL                        —
PCMOVLOJAITEM      CODFUNCCONT2   NUMBER(8,0)      Código do funcionario da segunda contagem            OPERACIONAL                        —
PCMOVLOJAITEM      CODFUNCCONT3   NUMBER(8,0)     Código do funcionario da terceira contagem            OPERACIONAL                        —
PCMOVLOJAITEM         DATACONT1          DATE                      Data da primeira contagem            OPERACIONAL                        —
PCMOVLOJAITEM         DATACONT2          DATE                       Data da segunda contagem            OPERACIONAL                        —
PCMOVLOJAITEM         DATACONT3          DATE                      Data da terceira contagem            OPERACIONAL                        —
PCMOVLOJAITEM         CANCELADO   VARCHAR2(1)                    Verificar se está cancelado            OPERACIONAL                        —
PCMOVLOJAITEM          QTCANCEL  NUMBER(22,6)                           Quantidade Cancelada            OPERACIONAL                        —
PCMOVLOJAITEM       CODAUXILIAR  NUMBER(20,0)                                  Cód. Auxiliar            OPERACIONAL                        —
PCMOVLOJAITEM       QTDEVOLVIDA  NUMBER(22,6)                Quantidade devolvida ao estoque            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*