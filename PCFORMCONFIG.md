# 📊 Tabela: PCFORMCONFIG

### Estrutura de Colunas e Restrições

      Tabela    Coluna  Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMCONFIG    CODIGO   NUMBER(8,0)                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFORMCONFIG    ROTINA   NUMBER(8,0)                                   Sem descrição            OPERACIONAL                        —
PCFORMCONFIG MATRICULA   NUMBER(8,0)                                   Sem descrição            OPERACIONAL                        —
PCFORMCONFIG      NOME VARCHAR2(250)                                   Sem descrição            OPERACIONAL                        —
PCFORMCONFIG   ARQUIVO          BLOB                                   Sem descrição            OPERACIONAL                        —
PCFORMCONFIG      JSON          CLOB JSON com a configuração do formulário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*