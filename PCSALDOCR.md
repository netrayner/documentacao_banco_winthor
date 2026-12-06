# 📊 Tabela: PCSALDOCR

### Estrutura de Colunas e Restrições

   Tabela               Coluna Tipo/Tamanho                                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSALDOCR             CODBANCO  NUMBER(4,0)                                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSALDOCR               CODCOB  VARCHAR2(4)                                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSALDOCR                 DATA         DATE                                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSALDOCR       VLSALDOINICIAL NUMBER(16,2)  Valor do saldo inicial, originalmente baseado na conciliação (futuramente descontinuará).            OPERACIONAL                        —
PCSALDOCR      VLSALDOCONCILID NUMBER(16,2)                                               Valor do saldo atual baseado em conciliação.            OPERACIONAL                        —
PCSALDOCR        DTULTCONCILIA         DATE                                                     Data da ultima conciliação dos saldos.            OPERACIONAL                        —
PCSALDOCR         VLSALDOFINAL NUMBER(18,6) Valor do saldo final, originalmente baseado na na conciliação (futuramente descontinuará).            OPERACIONAL                        —
PCSALDOCR              CODFUNC  NUMBER(6,0)                       Indica o código do funcionário responsável pelo fechamento do caixa.            OPERACIONAL                        —
PCSALDOCR           DTABERTURA         DATE                                                 Indica a data e hora de abertura do caixa.            OPERACIONAL                        —
PCSALDOCR     DTULTCOMPENSACAO         DATE                                                     Data da ultima compensação dos saldos.            OPERACIONAL                        —
PCSALDOCR    VLSALDOCOMPENSADO NUMBER(16,2)                                                                 Valor do saldo compensado.            OPERACIONAL                        —
PCSALDOCR         DTREFERENCIA         DATE                                                           Data de referência do resgistro.            OPERACIONAL                        —
PCSALDOCR            DTGERACAO         DATE                                                         Data em que o registro foi gerado.            OPERACIONAL                        —
PCSALDOCR VLSALDOINICIALCONCIL NUMBER(16,2)                                        Novo valor do saldo inicial baseado na conciliação.            OPERACIONAL                        —
PCSALDOCR   VLSALDOINICIALCOMP NUMBER(16,2)                                        Novo valor do saldo inicial baseado na compensação.            OPERACIONAL                        —
PCSALDOCR   VLSALDOFINALCONCIL NUMBER(16,2)                                          Novo valor do saldo final baseado na conciliação.            OPERACIONAL                        —
PCSALDOCR     VLSALDOFINALCOMP NUMBER(16,2)                                          Novo valor do saldo final baseado na compensação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*