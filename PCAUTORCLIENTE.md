# 📊 Tabela: PCAUTORCLIENTE

### Estrutura de Colunas e Restrições

        Tabela          Coluna  Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTORCLIENTE          CODCLI   NUMBER(6,0)                        Código cliente PC    CHAVE PRIMÁRIA (PK)                        —
PCAUTORCLIENTE     DEVEVALIDAR   VARCHAR2(1) Flag para verificar se assina o registro            OPERACIONAL                        —
PCAUTORCLIENTE            HASH VARCHAR2(100)                     Hash das informações            OPERACIONAL                        —
PCAUTORCLIENTE DATAATUALIZACAO          DATE          Data da atualização do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*