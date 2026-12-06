# 📊 Tabela: PCLOGEXCLUSAONFBONUS

### Estrutura de Colunas e Restrições

              Tabela        Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGEXCLUSAONFBONUS    CODUSUARIO  NUMBER(8,0) Cód. Usuario que exluiu as nf do bonus            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS          DATA         DATE                Data e hora da exclusão            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS      NUMBONUS  NUMBER(6,0)                        Número do bonus            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS       CODPROD  NUMBER(6,0)                        Cód. Do produto            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS       NUMNOTA NUMBER(10,0)                         Número da nota            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS   NUMTRANSENT NUMBER(10,0)                    Número de transação            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS          QTDE NUMBER(20,6)                       Qtde. estornada.            OPERACIONAL                        —
PCLOGEXCLUSAONFBONUS QTDE_ANTERIOR NUMBER(20,6)                         Qtde. anterior            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*