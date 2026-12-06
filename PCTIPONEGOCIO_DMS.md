# 📊 Tabela: PCTIPONEGOCIO_DMS

### Estrutura de Colunas e Restrições

           Tabela             Coluna  Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTIPONEGOCIO_DMS CODSEGMENTACAO_DMS  VARCHAR2(50)     Codigo da segmentacao - DMS - Unilever    CHAVE PRIMÁRIA (PK)                        —
PCTIPONEGOCIO_DMS CODTIPONEGOCIO_DMS  VARCHAR2(50) Codigo do tipo de negocio - DMS - Unilever    CHAVE PRIMÁRIA (PK)                        —
PCTIPONEGOCIO_DMS    NOMETIPONEGOCIO VARCHAR2(100)                    Nome do tipo de negocio            OPERACIONAL                        —
PCTIPONEGOCIO_DMS           SITUACAO   VARCHAR2(1) Indica se o registro está ativo oi inativo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*