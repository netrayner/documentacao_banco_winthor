# 📊 Tabela: PCOSVEICULO

### Estrutura de Colunas e Restrições

     Tabela           Coluna   Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOSVEICULO     CODOSVEICULO    NUMBER(6,0)                Código do veiculo            OPERACIONAL                        —
PCOSVEICULO            PLACA   VARCHAR2(10)       Numero da placa do veiculo            OPERACIONAL                        —
PCOSVEICULO      CODOSMODELO    NUMBER(6,0)      Código do modelo do veiculo            OPERACIONAL                        —
PCOSVEICULO              ANO    NUMBER(4,0)                   Ano do veiculo            OPERACIONAL                        —
PCOSVEICULO CODOSCOMBUSTIVEL    NUMBER(1,0) Código do combustivel do veiculo            OPERACIONAL                        —
PCOSVEICULO            MOTOR   VARCHAR2(50)    Descrição do motor do veiculo            OPERACIONAL                        —
PCOSVEICULO              OBS VARCHAR2(2000)           campo para observações            OPERACIONAL                        —
PCOSVEICULO       DTCADASTRO           DATE                 Data do cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*