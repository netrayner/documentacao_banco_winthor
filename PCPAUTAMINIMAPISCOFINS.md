# 📊 Tabela: PCPAUTAMINIMAPISCOFINS

### Estrutura de Colunas e Restrições

                Tabela            Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPAUTAMINIMAPISCOFINS  CODTRIBPISCOFINS  NUMBER(4,0)        Cód. Tributação    CHAVE PRIMÁRIA (PK)                        —
PCPAUTAMINIMAPISCOFINS               NCM  VARCHAR2(8)                    NCM    CHAVE PRIMÁRIA (PK)                        —
PCPAUTAMINIMAPISCOFINS    VALORMINIMOPIS NUMBER(22,6)    Valor mínimo de PIS            OPERACIONAL                        —
PCPAUTAMINIMAPISCOFINS VALORMINIMOCOFINS NUMBER(22,6) Valor mínimo de COFINS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*