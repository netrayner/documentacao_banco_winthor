# 📊 Tabela: PCROTINAOPCOES

### Estrutura de Colunas e Restrições

        Tabela      Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTINAOPCOES   CODROTINA  NUMBER(10,0)                Códido da rotina    CHAVE PRIMÁRIA (PK)                        —
PCROTINAOPCOES    CODOPCAO  NUMBER(10,0)                 Código da opção    CHAVE PRIMÁRIA (PK)                        —
PCROTINAOPCOES        NOME VARCHAR2(160)                   Nome da opção            OPERACIONAL                        —
PCROTINAOPCOES CODCONTROLE  NUMBER(10,0) Código de controle de permissão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*