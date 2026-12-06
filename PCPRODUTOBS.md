# 📊 Tabela: PCPRODUTOBS

### Estrutura de Colunas e Restrições

     Tabela  Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOBS   IDOBS  NUMBER(8,0)  Código sequencial.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOBS CODPROD  NUMBER(6,0)  Código do produto.            OPERACIONAL                        —
PCPRODUTOBS TIPOOBS  VARCHAR2(2) Tipo da observação.            OPERACIONAL                        —
PCPRODUTOBS   TEXTO         CLOB         Observação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*