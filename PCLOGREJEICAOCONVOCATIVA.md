# 📊 Tabela: PCLOGREJEICAOCONVOCATIVA

### Estrutura de Colunas e Restrições

                  Tabela    Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGREJEICAOCONVOCATIVA      DATA         DATE Data referente a recusa            OPERACIONAL                        —
PCLOGREJEICAOCONVOCATIVA     NUMOS NUMBER(10,0)   Numero da OS recusada            OPERACIONAL                        —
PCLOGREJEICAOCONVOCATIVA    TIPOOS  NUMBER(4,0)     Tipo da OS recusada            OPERACIONAL                        —
PCLOGREJEICAOCONVOCATIVA CODMOTIVO  NUMBER(6,0)  Motivo da recusa de OS            OPERACIONAL                        —
PCLOGREJEICAOCONVOCATIVA   CODFUNC  NUMBER(8,0) Funcionário que Recusou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*