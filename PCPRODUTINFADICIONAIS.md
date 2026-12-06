# 📊 Tabela: PCPRODUTINFADICIONAIS

### Estrutura de Colunas e Restrições

               Tabela    Coluna  Tipo/Tamanho                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTINFADICIONAIS   CODPROD   NUMBER(6,0)                                                          Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTINFADICIONAIS       SEQ   NUMBER(6,0)                                                                  Sequência    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTINFADICIONAIS DESCRICAO VARCHAR2(100)                                                                  Descrição            OPERACIONAL                        —
PCPRODUTINFADICIONAIS      TIPO   VARCHAR2(2) Tipo: aplicação, observação, Nº Original, Nº Original Anterior, Sinônimos.            OPERACIONAL                        —
PCPRODUTINFADICIONAIS     ORDEM   NUMBER(6,0)                                      Ordem de vizualização das informações            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*