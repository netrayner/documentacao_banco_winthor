# 📊 Tabela: PCCREDITONEGADOCLIENTE

### Estrutura de Colunas e Restrições

                Tabela           Coluna   Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCREDITONEGADOCLIENTE           CODCLI    NUMBER(9,0)       Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCCREDITONEGADOCLIENTE DATAHORAINCLUSAO           DATE Data e hora da inclusão    CHAVE PRIMÁRIA (PK)                        —
PCCREDITONEGADOCLIENTE            VALOR   NUMBER(10,2)                   Valor            OPERACIONAL                        —
PCCREDITONEGADOCLIENTE           MOTIVO VARCHAR2(2000)                  Motivo            OPERACIONAL                        —
PCCREDITONEGADOCLIENTE  CODFUNCINCLUSAO    NUMBER(8,0)    Funcionário inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*