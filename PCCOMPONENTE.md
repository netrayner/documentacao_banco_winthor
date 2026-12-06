# 📊 Tabela: PCCOMPONENTE

### Estrutura de Colunas e Restrições

      Tabela      Coluna   Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMPONENTE     CODCOMP    NUMBER(6,0)         Código do componente    CHAVE PRIMÁRIA (PK)                        —
PCCOMPONENTE CODPRODBASE    NUMBER(6,0)       Código do produto base            OPERACIONAL                        —
PCCOMPONENTE CODPRODCOMP   VARCHAR2(20) Código do produto componente            OPERACIONAL                        —
PCCOMPONENTE    CADASTRO    VARCHAR2(1)                     Cadastro            OPERACIONAL                        —
PCCOMPONENTE   DESCRICAO  VARCHAR2(100)                    Descrição            OPERACIONAL                        —
PCCOMPONENTE  OBSERVACAO VARCHAR2(1000)                   Observação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*