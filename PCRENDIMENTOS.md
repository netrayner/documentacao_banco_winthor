# 📊 Tabela: PCRENDIMENTOS

### Estrutura de Colunas e Restrições

       Tabela      Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRENDIMENTOS     CODPROD  NUMBER(6,0)           Código do produto.            OPERACIONAL                        —
PCRENDIMENTOS       NUMOP  NUMBER(8,0)                Número da OP.            OPERACIONAL                        —
PCRENDIMENTOS       QTENT NUMBER(22,8) Quantidade da entrada na OP.            OPERACIONAL                        —
PCRENDIMENTOS      QTSAID NUMBER(22,8)   Quantidade de saída na OP.            OPERACIONAL                        —
PCRENDIMENTOS CODFUNCLANC  NUMBER(8,0)       Código do Funcionário.            OPERACIONAL                        —
PCRENDIMENTOS      DTLANC         DATE          Data de Lançamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*