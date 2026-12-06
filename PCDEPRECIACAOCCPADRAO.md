# 📊 Tabela: PCDEPRECIACAOCCPADRAO

### Estrutura de Colunas e Restrições

               Tabela            Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEPRECIACAOCCPADRAO CODIGOCENTROCUSTO VARCHAR2(40)                      Código do Centro de Custos    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAOCCPADRAO     CODPLANOCONTA  NUMBER(5,0)                       Código do Plano de Contas    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAOCCPADRAO    CODREDUZIDO_PC VARCHAR2(12)               Código Reduzido da Conta Contábil    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAOCCPADRAO   TIPODEPRECIACAO  VARCHAR2(1) B-VALOR BEM C-VALOR CORRIGIDO A-VALOR ATRIBUIDO    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAOCCPADRAO        PERCENTUAL NUMBER(10,6)                            Percentual de Rateio            OPERACIONAL                        —
PCDEPRECIACAOCCPADRAO          CODGRUPO  NUMBER(6,0)                                 Código do Grupo    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*