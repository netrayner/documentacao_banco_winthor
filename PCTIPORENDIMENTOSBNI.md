# 📊 Tabela: PCTIPORENDIMENTOSBNI

### Estrutura de Colunas e Restrições

              Tabela            Coluna   Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTIPORENDIMENTOSBNI CODTIPORENDIMENTO   NUMBER(10,0) Não\tCódigo natureza do rendimento    CHAVE PRIMÁRIA (PK)                        —
PCTIPORENDIMENTOSBNI         DESCRICAO VARCHAR2(1000)             Natureza de rendimento            OPERACIONAL                        —
PCTIPORENDIMENTOSBNI RENDIMENTO_ISENTO  VARCHAR2(100)     Códigos de Rendimentos Isentos            OPERACIONAL                        —
PCTIPORENDIMENTOSBNI           TRIBUTO  VARCHAR2(100)                Códigos de tributos            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*