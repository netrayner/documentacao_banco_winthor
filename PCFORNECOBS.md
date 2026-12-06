# 📊 Tabela: PCFORNECOBS

### Estrutura de Colunas e Restrições

     Tabela    Coluna Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORNECOBS     IDOBS  NUMBER(8,0)     ID da observação.    CHAVE PRIMÁRIA (PK)                        —
PCFORNECOBS CODFORNEC  NUMBER(6,0) Código do fornecedor.            OPERACIONAL                        —
PCFORNECOBS   TIPOOBS  VARCHAR2(3)   Tipo da observação.            OPERACIONAL                        —
PCFORNECOBS     TEXTO         CLOB  Texto da obsersação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*