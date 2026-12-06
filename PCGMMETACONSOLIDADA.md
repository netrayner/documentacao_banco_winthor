# 📊 Tabela: PCGMMETACONSOLIDADA

### Estrutura de Colunas e Restrições

             Tabela             Coluna  Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGMMETACONSOLIDADA            CODMETA  NUMBER(10,0)                       Código da meta    CHAVE PRIMÁRIA (PK)                        —
PCGMMETACONSOLIDADA        CODTIPOMETA  NUMBER(10,0)               Código do tipo de meta    CHAVE PRIMÁRIA (PK)                        —
PCGMMETACONSOLIDADA       CODINDICADOR  NUMBER(10,0)                  Código do indicador    CHAVE PRIMÁRIA (PK)                        —
PCGMMETACONSOLIDADA        COLABORADOR VARCHAR2(255)          Nome do colaborador da meta            OPERACIONAL                        —
PCGMMETACONSOLIDADA DTULTPROCESSAMENTO          DATE Data do último processamento da meta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*