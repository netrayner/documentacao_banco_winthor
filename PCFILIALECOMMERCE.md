# 📊 Tabela: PCFILIALECOMMERCE

### Estrutura de Colunas e Restrições

           Tabela              Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILIALECOMMERCE                  ID  NUMBER(10,0)                      Indentifcador de registro    CHAVE PRIMÁRIA (PK)                        —
PCFILIALECOMMERCE               TOKEN VARCHAR2(500)                                          Token            OPERACIONAL                        —
PCFILIALECOMMERCE            LINKLOJA VARCHAR2(150)                                   Link da loja            OPERACIONAL                        —
PCFILIALECOMMERCE               ATIVO   NUMBER(1,0)                          Informa se está ativo            OPERACIONAL                        —
PCFILIALECOMMERCE     USAMULTIESTOQUE   NUMBER(1,0) Define se filial usa processo de multi estoque            OPERACIONAL                        —
PCFILIALECOMMERCE     USAMULTIREMESSA   NUMBER(1,0) Define se filial usa processo de multi remessa            OPERACIONAL                        —
PCFILIALECOMMERCE CONVERTERESTOQUEKIT   NUMBER(1,0)      Flag para determinar conversão do estoque            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*