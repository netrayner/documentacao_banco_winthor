# 📊 Tabela: PCREGISTROCIRURGIA

### Estrutura de Colunas e Restrições

            Tabela              Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREGISTROCIRURGIA         NUMCIRURGIA  NUMBER(10,0)              Num. Cirurgia    CHAVE PRIMÁRIA (PK)                        —
PCREGISTROCIRURGIA   CODMEDICOCIRURGIA   NUMBER(6,0)                Cód. Médico            OPERACIONAL                        —
PCREGISTROCIRURGIA CODPACIENTECIRURGIA   NUMBER(9,0)              Cód. Paciente            OPERACIONAL                        —
PCREGISTROCIRURGIA          DTCIRURGIA          DATE           Data da Cirurgia            OPERACIONAL                        —
PCREGISTROCIRURGIA         ORDEMCOMPRA  VARCHAR2(20)            Ordem de Compra            OPERACIONAL                        —
PCREGISTROCIRURGIA            CONVENIO  VARCHAR2(30)                   Convênio            OPERACIONAL                        —
PCREGISTROCIRURGIA          OBSERVACAO VARCHAR2(100)                Observações            OPERACIONAL                        —
PCREGISTROCIRURGIA      CODPROMOCAOMED   NUMBER(9,0)            Código Promoção            OPERACIONAL                        —
PCREGISTROCIRURGIA     CODTIPOCIRURGIA   NUMBER(6,0) Codigo Do Tipo De Cirurgia            OPERACIONAL                        —
PCREGISTROCIRURGIA         CODCONVENIO   NUMBER(6,0)         Codigo Do Convenio            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*