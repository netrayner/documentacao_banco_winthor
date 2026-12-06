# 📊 Tabela: PCREQUISICAOAPI

### Estrutura de Colunas e Restrições

         Tabela      Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREQUISICAOAPI     SISTEMA VARCHAR2(100)               Sistema que recebeu a requisição            OPERACIONAL                        —
PCREQUISICAOAPI    HOSTNAME VARCHAR2(100) Nome do servidor em que o sistema está rodando            OPERACIONAL                        —
PCREQUISICAOAPI DATAINICIAL          DATE         Data da primeira requisição processada            OPERACIONAL                        —
PCREQUISICAOAPI   DATAFINAL          DATE           Data da última requisição processada            OPERACIONAL                        —
PCREQUISICAOAPI        HASH VARCHAR2(100)                           Hash de autenticação            OPERACIONAL                        —
PCREQUISICAOAPI       DADOS          CLOB                              Dados processados            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*