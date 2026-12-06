# 📊 Tabela: PCSPEDNOTASEXPLICATIVAS

### Estrutura de Colunas e Restrições

                 Tabela          Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSPEDNOTASEXPLICATIVAS       CODFILIAL  VARCHAR2(2)           Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCSPEDNOTASEXPLICATIVAS             ANO  NUMBER(4,0)           Ano de exercício    CHAVE PRIMÁRIA (PK)                        —
PCSPEDNOTASEXPLICATIVAS          ORIGEM VARCHAR2(10)         Origem do registro    CHAVE PRIMÁRIA (PK)                        —
PCSPEDNOTASEXPLICATIVAS NOTAEXPLICATIVA         CLOB Nota explicativa para SPED            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*