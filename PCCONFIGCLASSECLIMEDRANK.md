# 📊 Tabela: PCCONFIGCLASSECLIMEDRANK

### Estrutura de Colunas e Restrições

                  Tabela       Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGCLASSECLIMEDRANK    CODCONFIG  NUMBER(2,0)                                        Código    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCLASSECLIMEDRANK FAIXAINICIAL  NUMBER(6,0)  Faixa inicial da configuração de classe rank    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCLASSECLIMEDRANK   FAIXAFINAL  NUMBER(6,0)   Faixa final da configuração de classe  rank    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCLASSECLIMEDRANK  CLASSEVENDA  VARCHAR2(1) Tipo de juros da configuração de classe  rank            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*