# 📊 Tabela: PCPRODCONTROLEVENDA

### Estrutura de Colunas e Restrições

             Tabela                 Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODCONTROLEVENDA                CODPROD  NUMBER(6,0)                       Código do Produto    CHAVE PRIMÁRIA (PK)                        —
PCPRODCONTROLEVENDA   CODTIPOCONTROLEVENDA  NUMBER(3,0)     Código do Tipo de Controle de Venda    CHAVE PRIMÁRIA (PK)                        —
PCPRODCONTROLEVENDA      QTLIMISENCAOPFMES NUMBER(16,3)   Qt. Limite Isenção Pessoa Fisica Mês.            OPERACIONAL                        —
PCPRODCONTROLEVENDA      QTLIMISENCAOPJMES NUMBER(16,3) Qt. Limite Isenção Pessoa Juridica Mês.            OPERACIONAL                        —
PCPRODCONTROLEVENDA QTLIMISENCAODISTRIBMES NUMBER(16,3)         Qt. Limite Isenção Distribuidor            OPERACIONAL                        —
PCPRODCONTROLEVENDA           QTLIMPESOMES NUMBER(16,3)         Peso limite autorizado por mês.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*