# 📊 Tabela: PCTREINAMENTO

### Estrutura de Colunas e Restrições

       Tabela     Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTREINAMENTO  DESCRICAO VARCHAR2(100)      Descrição do Treinamento            OPERACIONAL                        —
PCTREINAMENTO      ORDEM   NUMBER(4,0)          Ordem do Treinamento            OPERACIONAL                        —
PCTREINAMENTO  CODMODULO   NUMBER(4,0)  Código do Modulo Treinamento CHAVE ESTRANGEIRA (FK)           PCMODTREINAMENTO
PCTREINAMENTO   ENDERECO VARCHAR2(500) Endereço(link) do treinamento            OPERACIONAL                        —
PCTREINAMENTO DTINCLUSAO          DATE              Data de Inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*