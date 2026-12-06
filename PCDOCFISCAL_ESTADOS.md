# 📊 Tabela: PCDOCFISCAL_ESTADOS

### Estrutura de Colunas e Restrições

             Tabela              Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCFISCAL_ESTADOS               SIGLA  VARCHAR2(5) Sigla da Unidade de Emissão de Documento    CHAVE PRIMÁRIA (PK)                        —
PCDOCFISCAL_ESTADOS                NOME VARCHAR2(50)                 Nome da Unidade Federado            OPERACIONAL                        —
PCDOCFISCAL_ESTADOS    TIPOCONTINGENCIA  VARCHAR2(5)            Tipo de Contingencia para NFe            OPERACIONAL                        —
PCDOCFISCAL_ESTADOS TIPOCONTINGENCIACTE  VARCHAR2(5)            Tipo de Contingencia para CTe            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*