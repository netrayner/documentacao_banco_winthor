# 📊 Tabela: PCINFOEQUIPAMENTO

### Estrutura de Colunas e Restrições

           Tabela      Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINFOEQUIPAMENTO EQUIPAMENTO VARCHAR2(60)              Identificação do equipamento    CHAVE PRIMÁRIA (PK)                        —
PCINFOEQUIPAMENTO      SERVER  VARCHAR2(1) Identifica se o equipamento é um servidor    CHAVE PRIMÁRIA (PK)                        —
PCINFOEQUIPAMENTO        INFO         CLOB                Informações do equipamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*