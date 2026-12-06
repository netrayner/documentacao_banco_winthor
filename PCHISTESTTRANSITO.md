# 📊 Tabela: PCHISTESTTRANSITO

### Estrutura de Colunas e Restrições

           Tabela         Coluna Tipo/Tamanho                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTESTTRANSITO           DATA         DATE                                              Data do histórico    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTTRANSITO      CODFILIAL  VARCHAR2(2)                                               Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTTRANSITO        CODPROD  NUMBER(6,0)                                              Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTTRANSITO POSSECODFORNEC  NUMBER(6,0) Código do fornecedor (empresa) que está de posse da mercadoria    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTTRANSITO     QTTRANSITO NUMBER(22,8)                       Quantidade em Trânsito definido por CNPJ            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*