# 📊 Tabela: PCRENDIMENTOSPEDIRPJ

### Estrutura de Colunas e Restrições

              Tabela              Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRENDIMENTOSPEDIRPJ          CODSERVICO  NUMBER(10,0)                   Código do serviço    CHAVE PRIMÁRIA (PK)                        —
PCRENDIMENTOSPEDIRPJ   CODTIPORENDIMENTO  NUMBER(10,0)       Código natureza do rendimento            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ        VALORBRUTONF  NUMBER(14,2)          Valor total da nota fiscal            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ  VALORBASERENTENCAO  NUMBER(14,2)            Valor base de retenção\t            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ        PERCRETENCAO  NUMBER(14,2)        Percentual alíquota retenção            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ     VALORRETENCAOIR  NUMBER(14,2)                   Valor retenção IR            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ    VALORRETENCAOPIS  NUMBER(14,2)                  Valor retenção PIS            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ VALORRETENCAOCOFINS  NUMBER(14,2)               Valor retenção COFINS            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ   VALORRETENCAOCSLL  NUMBER(14,2)                 Valor retenção CSLL            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ         OBSERVACOES VARCHAR2(200)                Campo de observações            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ     PERCRETENCAOPCC   NUMBER(6,2)    Percentual alíquota retenção PCC            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ    VALORRETENCAOPCC  NUMBER(14,2)                  Valor retenção PCC            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ      PERCRETENCAOIR   NUMBER(6,2)     Percentual alíquota retenção IR            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ     PERCRETENCAOPIS   NUMBER(6,2)    Percentual alíquota retenção PIS            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ  PERCRETENCAOCOFINS   NUMBER(6,2) Percentual alíquota retenção COFINS            OPERACIONAL                        —
PCRENDIMENTOSPEDIRPJ    PERCRETENCAOCSLL   NUMBER(6,2)   Percentual alíquota retenção CSLL            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*