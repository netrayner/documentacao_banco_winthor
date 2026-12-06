# 📊 Tabela: PCOCORBC

### Estrutura de Colunas e Restrições

  Tabela        Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOCORBC      NUMBANCO   NUMBER(4,0)                                         Sem descrição            OPERACIONAL                        —
PCOCORBC CODOCORRENCIA   VARCHAR2(3)                                         Sem descrição            OPERACIONAL                        —
PCOCORBC    OCORRENCIA VARCHAR2(100)                                         Sem descrição            OPERACIONAL                        —
PCOCORBC         BAIXA   VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCOCORBC        TARIFA  NUMBER(16,3)                                         Sem descrição            OPERACIONAL                        —
PCOCORBC  OCORCARTORIO   VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCOCORBC      PROTESTO   VARCHAR2(1)            Indica a ocorrência de protesto.            OPERACIONAL                        —
PCOCORBC     TIPOOCORR   NUMBER(3,0)      Indica o tipo da ocorrência magnética.            OPERACIONAL                        —
PCOCORBC  CHDESCONTADO   VARCHAR2(1) Indica a ocorrência para cheque descontado.            OPERACIONAL                        —
PCOCORBC   CHDEVOLVIDO   VARCHAR2(1)  Indica a ocorrência para cheque devolvido.            OPERACIONAL                        —
PCOCORBC   GERARTARIFA   VARCHAR2(1)                    Gerar valores de tarifa?            OPERACIONAL                        —
PCOCORBC      CODBANCO   NUMBER(4,0)               Código do Banco da Ocorrência            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*