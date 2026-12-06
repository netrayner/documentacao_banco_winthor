# 📊 Tabela: PCCONFIGROTINA

### Estrutura de Colunas e Restrições

        Tabela    Coluna   Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGROTINA CODROTINA    NUMBER(8,0)            Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGROTINA CODFILIAL    VARCHAR2(2) Código da rotina do WinThor    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGROTINA      NOME  VARCHAR2(150)        Nome da configuração    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGROTINA     VALOR VARCHAR2(1000)       Valor da configuração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*