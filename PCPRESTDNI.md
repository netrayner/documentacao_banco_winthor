# 📊 Tabela: PCPRESTDNI

### Estrutura de Colunas e Restrições

    Tabela          Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRESTDNI   NUMTRANSVENDA NUMBER(10,0)      Núm. Transação venda titulo.            OPERACIONAL                        —
PCPRESTDNI           PREST  VARCHAR2(2)        Núm.  Prestação do título.            OPERACIONAL                        —
PCPRESTDNI           VALOR NUMBER(14,2)                 Valor associação.            OPERACIONAL                        —
PCPRESTDNI   NUMTRANSBAIXA NUMBER(10,0)          Núm. Transação da baixa.            OPERACIONAL                        —
PCPRESTDNI         DTBAIXA         DATE                    Data da baixa.            OPERACIONAL                        —
PCPRESTDNI        CODBANCO  NUMBER(4,0)                  Código do banco.            OPERACIONAL                        —
PCPRESTDNI          NUMDOC VARCHAR2(20)               Núm. Identificação.            OPERACIONAL                        —
PCPRESTDNI  NUMTRANSORIGEM NUMBER(10,0) Núm. Transação do lançamento DNI.            OPERACIONAL                        —
PCPRESTDNI NUMTRANSESTORNO NUMBER(10,0)  Núm. Transação do estorno baixa.            OPERACIONAL                        —
PCPRESTDNI  DTESTORNOBAIXA         DATE         Data do estorno da baixa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*