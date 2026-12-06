# 📊 Tabela: PCTERMINALPORTUARIO

### Estrutura de Colunas e Restrições

             Tabela      Coluna Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTERMINALPORTUARIO CODTERMINAL NUMBER(10,0)                           Código do Terminal Portuário.    CHAVE PRIMÁRIA (PK)                        —
PCTERMINALPORTUARIO   DESCRICAO VARCHAR2(40)                        Descrição do Terminal Portuário.            OPERACIONAL                        —
PCTERMINALPORTUARIO    CODPORTO NUMBER(10,0) Código do Porto onde o Terminal Portuário está situado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*