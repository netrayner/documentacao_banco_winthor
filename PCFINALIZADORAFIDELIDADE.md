# 📊 Tabela: PCFINALIZADORAFIDELIDADE

### Estrutura de Colunas e Restrições

                  Tabela          Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFINALIZADORAFIDELIDADE   CODFIDELIDADE  NUMBER(6,0)   Codigo da fidelidade    CHAVE PRIMÁRIA (PK)                        —
PCFINALIZADORAFIDELIDADE CODFINALIZADORA  NUMBER(6,0) Codigo da finalizadora    CHAVE PRIMÁRIA (PK)                        —
PCFINALIZADORAFIDELIDADE           ATIVO  VARCHAR2(1)      S Ativo N Inativo            OPERACIONAL                        —
PCFINALIZADORAFIDELIDADE       DTALTERC5         DATE      Data de alteracao            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*