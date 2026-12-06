# 📊 Tabela: PCPECA

### Estrutura de Colunas e Restrições

Tabela           Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPECA          CODPECA NUMBER(10,0)                               Código da Peça    CHAVE PRIMÁRIA (PK)                        —
PCPECA     REGISTROPECA VARCHAR2(15)                                          Sem descrição            OPERACIONAL                        —
PCPECA        DESCRICAO VARCHAR2(40)                            Descrição da Peça            OPERACIONAL                        —
PCPECA        CODFORNEC  NUMBER(6,0)                         Código do Fornecedor            OPERACIONAL                        —
PCPECA          CODEPTO NUMBER(10,0)                       Código do Departamento            OPERACIONAL                        —
PCPECA           CODSEC  NUMBER(6,0)                              Código da Seção            OPERACIONAL                        —
PCPECA     CODCATEGORIA  NUMBER(6,0)                          Código da Categoria            OPERACIONAL                        —
PCPECA  CODSUBCATEGORIA  NUMBER(6,0)                      Código da Sub-Categoria            OPERACIONAL                        —
PCPECA         CODMARCA  NUMBER(8,0)                              Código da Marca            OPERACIONAL                        —
PCPECA REGISTROPECANOVO VARCHAR2(15)                                          Sem descrição            OPERACIONAL                        —
PCPECA   PRECOORCAMENTO NUMBER(24,6)                   Preço de Orçamento da Peça            OPERACIONAL                        —
PCPECA          CODPROD  NUMBER(6,0)                               Código Produto            OPERACIONAL                        —
PCPECA           STATUS  VARCHAR2(1) Define se a peça está ativa(A) ou Inativa(I)            OPERACIONAL                        —
PCPECA       DTEXCLUSAO         DATE                     Data de Exclusão da Peça            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*