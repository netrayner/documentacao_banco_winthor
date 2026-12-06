# 📊 Tabela: PCROTINACOLETOR

### Estrutura de Colunas e Restrições

         Tabela         Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTINACOLETOR      CODROTINA  NUMBER(10,0)   Código da rotina do coletor    CHAVE PRIMÁRIA (PK)                        —
PCROTINACOLETOR      DESCRICAO VARCHAR2(100)           Descrição da rotina            OPERACIONAL                        —
PCROTINACOLETOR NOMEFORMULARIO VARCHAR2(100) Formulário Interno no Coletor            OPERACIONAL                        —
PCROTINACOLETOR        CONEXAO  VARCHAR2(20)               Tipo de conexão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*