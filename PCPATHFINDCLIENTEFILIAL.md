# 📊 Tabela: PCPATHFINDCLIENTEFILIAL

### Estrutura de Colunas e Restrições

                 Tabela         Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPATHFINDCLIENTEFILIAL      CODFILIAL  VARCHAR2(2)                Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCPATHFINDCLIENTEFILIAL         CODCLI  NUMBER(6,0)               código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCPATHFINDCLIENTEFILIAL DTSYNCPATHFIND         DATE                      data atual            OPERACIONAL                        —
PCPATHFINDCLIENTEFILIAL      CODSEQEND  NUMBER(6,0) Código de sequencia do endereço    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*