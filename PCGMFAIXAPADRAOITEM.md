# 📊 Tabela: PCGMFAIXAPADRAOITEM

### Estrutura de Colunas e Restrições

             Tabela      Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGMFAIXAPADRAOITEM      CODIGO NUMBER(10,0) Código do item da faixa padrão    CHAVE PRIMÁRIA (PK)            PCGMFAIXAPADRAO
PCGMFAIXAPADRAOITEM       ORDEM NUMBER(10,0)  Ordem do item na faixa padrão    CHAVE PRIMÁRIA (PK)                        —
PCGMFAIXAPADRAOITEM PERCINICIAL  NUMBER(8,2)     Percentual inicial do item            OPERACIONAL                        —
PCGMFAIXAPADRAOITEM   PERCFINAL  NUMBER(8,2)       Percentual final do item            OPERACIONAL                        —
PCGMFAIXAPADRAOITEM        PESO  NUMBER(8,3)                   Peso do item            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*