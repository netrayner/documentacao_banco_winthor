# 📊 Tabela: PCCOMRCALANC

### Estrutura de Colunas e Restrições

      Tabela     Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMRCALANC     NUMSEQ  NUMBER(18,0)                          Vínculo com PCCOMRCA            OPERACIONAL                        —
PCCOMRCALANC     RECNUM   NUMBER(8,0)                            Vínculo com PCLANC            OPERACIONAL                        —
PCCOMRCALANC       TIPO   VARCHAR2(1) P - Pagamento, I - Imposto, C - Contrapartida            OPERACIONAL                        —
PCCOMRCALANC OBSERVACAO VARCHAR2(100)                                    Observação            OPERACIONAL                        —
PCCOMRCALANC     DTLANC          DATE                               Data Lançamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*