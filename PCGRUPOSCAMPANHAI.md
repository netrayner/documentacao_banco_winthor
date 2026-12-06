# 📊 Tabela: PCGRUPOSCAMPANHAI

### Estrutura de Colunas e Restrições

           Tabela     Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRUPOSCAMPANHAI   CODGRUPO  NUMBER(9,0)                          Código do grupo    CHAVE PRIMÁRIA (PK)                        —
PCGRUPOSCAMPANHAI    CODITEM  NUMBER(9,0) Código do item do grupo (RCA ou Produto)    CHAVE PRIMÁRIA (PK)                        —
PCGRUPOSCAMPANHAI DTEXCLUSAO         DATE                         Data da exclusão            OPERACIONAL                        —
PCGRUPOSCAMPANHAI DTMXSALTER         DATE                                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*