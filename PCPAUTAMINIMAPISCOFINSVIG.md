# 📊 Tabela: PCPAUTAMINIMAPISCOFINSVIG

### Estrutura de Colunas e Restrições

                   Tabela            Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPAUTAMINIMAPISCOFINSVIG  CODTRIBPISCOFINS  NUMBER(4,0)        Cód. Tributação    CHAVE PRIMÁRIA (PK)                        —
PCPAUTAMINIMAPISCOFINSVIG          DTINICIO         DATE                    NCM    CHAVE PRIMÁRIA (PK)                        —
PCPAUTAMINIMAPISCOFINSVIG           DTFINAL         DATE    Valor mínimo de PIS    CHAVE PRIMÁRIA (PK)                        —
PCPAUTAMINIMAPISCOFINSVIG               NCM  VARCHAR2(8)                    NCM    CHAVE PRIMÁRIA (PK)                        —
PCPAUTAMINIMAPISCOFINSVIG    VALORMINIMOPIS NUMBER(22,6)    Valor mínimo de PIS            OPERACIONAL                        —
PCPAUTAMINIMAPISCOFINSVIG VALORMINIMOCOFINS NUMBER(22,6) Valor mínimo de COFINS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*