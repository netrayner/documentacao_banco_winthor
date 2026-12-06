# 📊 Tabela: PCVIATRANSPORTE

### Estrutura de Colunas e Restrições

         Tabela            Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVIATRANSPORTE            CODVIA NUMBER(10,0)            Código da Via de Transporte.    CHAVE PRIMÁRIA (PK)                        —
PCVIATRANSPORTE         DESCRICAO VARCHAR2(40)         Descrição da Via de Transporte.            OPERACIONAL                        —
PCVIATRANSPORTE       CODSISCOMEX NUMBER(10,0)   Código SISCOMEX da Via de Transporte.            OPERACIONAL                        —
PCVIATRANSPORTE TIPOVIATRANSPORTE NUMBER(10,0) Tipo de via de transporte da mercadoria            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*