# 📊 Tabela: PCNFSAIDSERIE

### Estrutura de Colunas e Restrições

       Tabela     Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFSAIDSERIE    CODPROD  NUMBER(6,0)            Indica o código produto.    CHAVE PRIMÁRIA (PK)                        —
PCNFSAIDSERIE   NUMSERIE VARCHAR2(25) Indica o numero serie dos produtos.    CHAVE PRIMÁRIA (PK)                        —
PCNFSAIDSERIE DTCADASTRO         DATE          Indica a Data de Cadastro.            OPERACIONAL                        —
PCNFSAIDSERIE    CODUSUR  NUMBER(4,0)         Indica o código do usuário.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*