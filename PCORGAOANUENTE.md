# 📊 Tabela: PCORGAOANUENTE

### Estrutura de Colunas e Restrições

        Tabela          Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORGAOANUENTE CODORGAOANUENTE   VARCHAR2(8)    Código do Orgãos Anuentes    CHAVE PRIMÁRIA (PK)                        —
PCORGAOANUENTE       DESCRICAO VARCHAR2(100) Descrição do Orgãos Anuentes            OPERACIONAL                        —
PCORGAOANUENTE      DTCADASTRO          DATE              Data do Vinculo            OPERACIONAL                        —
PCORGAOANUENTE      CODUSUARIO   NUMBER(8,0)   Código do usuário Cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*