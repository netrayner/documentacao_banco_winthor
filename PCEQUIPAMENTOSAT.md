# 📊 Tabela: PCEQUIPAMENTOSAT

### Estrutura de Colunas e Restrições

          Tabela          Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEQUIPAMENTOSAT          NUMSAT  NUMBER(4,0)          Número de cadastro de SAT            OPERACIONAL                        —
PCEQUIPAMENTOSAT        NUMSERIE VARCHAR2(13)    Número de série equipamento SAT    CHAVE PRIMÁRIA (PK)                        —
PCEQUIPAMENTOSAT           MARCA VARCHAR2(20)              Marca equipamento SAT    CHAVE PRIMÁRIA (PK)                        —
PCEQUIPAMENTOSAT          MODELO VARCHAR2(20)             Modelo equipamento SAT            OPERACIONAL                        —
PCEQUIPAMENTOSAT          VERSAO VARCHAR2(20)             Versão equipamento SAT            OPERACIONAL                        —
PCEQUIPAMENTOSAT     CODATIVACAO VARCHAR2(20) Código de ativação equipamento SAT            OPERACIONAL                        —
PCEQUIPAMENTOSAT TIPOEQUIPAMENTO  VARCHAR2(3)                Tipo de Equipamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*