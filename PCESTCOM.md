# 📊 Tabela: PCESTCOM

### Estrutura de Colunas e Restrições

  Tabela          Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTCOM     NUMTRANSENT NUMBER(10,0)                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTCOM     VLDEVOLUCAO NUMBER(14,2)                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM       VLESTORNO NUMBER(14,2)                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM       DTESTORNO         DATE                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM         CODUSUR  NUMBER(4,0)                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM         CODFUNC  NUMBER(8,0)                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM   NUMTRANSVENDA NUMBER(10,0)                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM       HISTORICO VARCHAR2(60)                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM          DTLANC         DATE                                                 Sem descrição            OPERACIONAL                        —
PCESTCOM    VLESTORNOCMV NUMBER(18,6)                         Indica o valor estorno CMV.            OPERACIONAL                        —
PCESTCOM        CODUSUR2  NUMBER(6,0)           Indica o código do primeiro profissional.            OPERACIONAL                        —
PCESTCOM        CODUSUR3  NUMBER(6,0)            Indica o código do segundo profissional.            OPERACIONAL                        —
PCESTCOM        CODUSUR4  NUMBER(6,0)           Indica o código do terceiro profissional.            OPERACIONAL                        —
PCESTCOM      VLESTORNO2 NUMBER(14,2) Data de pagamento comisão do primeiro profissional.            OPERACIONAL                        —
PCESTCOM      VLESTORNO3 NUMBER(14,2)  Data de pagamento comisão do segundo profissional.            OPERACIONAL                        —
PCESTCOM      VLESTORNO4 NUMBER(14,2)  Data de pagamento comisão do segundo profissional.            OPERACIONAL                        —
PCESTCOM   DTPAGCOMISSAO         DATE Data de pagamento da comissão referente a devolução            OPERACIONAL                        —
PCESTCOM DTPAGCOMISSAOOP         DATE                  Fechamento de comissão do Operador            OPERACIONAL                        —
PCESTCOM      DTMXSALTER         DATE                                                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*