# 📊 Tabela: PCTRAFEGOREGISTROS

### Estrutura de Colunas e Restrições

            Tabela     Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRAFEGOREGISTROS       DATA          DATE             Data de inclusão do registro.            OPERACIONAL                        —
PCTRAFEGOREGISTROS     TABELA  VARCHAR2(30)                       Tabela do registro.            OPERACIONAL                        —
PCTRAFEGOREGISTROS VALORROWID  VARCHAR2(40)      Identificação do registro na origem.            OPERACIONAL                        —
PCTRAFEGOREGISTROS        TAG   VARCHAR2(3)                Identificação da operação.            OPERACIONAL                        —
PCTRAFEGOREGISTROS        OBS VARCHAR2(200) Observações sobre a inclusão do registro.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*