# 📊 Tabela: PCONBOARDPAGEDIVS

### Estrutura de Colunas e Restrições

           Tabela    Coluna  Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCONBOARDPAGEDIVS     IDDIV   NUMBER(6,0)                         Código da DIV    CHAVE PRIMÁRIA (PK)                        —
PCONBOARDPAGEDIVS    IDPAGE   NUMBER(6,0) Código da Página a que a DIV pertence            OPERACIONAL                        —
PCONBOARDPAGEDIVS SEQUENCIA   NUMBER(6,0)          Sequencia de Exibição da DIV            OPERACIONAL                        —
PCONBOARDPAGEDIVS    TITULO VARCHAR2(200)                         Título da DIV            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*