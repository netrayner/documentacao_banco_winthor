# 📊 Tabela: PCPEDCOMPRAOPERLOGITE

### Estrutura de Colunas e Restrições

               Tabela          Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDCOMPRAOPERLOGITE          NUMPED NUMBER(15,0)                  Número do Pedido    CHAVE PRIMÁRIA (PK)                        —
PCPEDCOMPRAOPERLOGITE         CODPROD  NUMBER(6,0)                 Código do Produto    CHAVE PRIMÁRIA (PK)                        —
PCPEDCOMPRAOPERLOGITE          NUMSEQ NUMBER(20,0)              Código do Fornecedor    CHAVE PRIMÁRIA (PK)                        —
PCPEDCOMPRAOPERLOGITE           QTPED NUMBER(20,6)                      Qtde. Pedida            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGITE         QTATEND NUMBER(20,6)                    Qtde. Atendida            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGITE INTEGRADORAPROD  NUMBER(6,0)  Código da Integradora do Produto            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGITE           PRECO NUMBER(18,6)                  Preço do Produto            OPERACIONAL                        —
PCPEDCOMPRAOPERLOGITE        PERCDESC NUMBER(12,4) Percentual de desconto do produto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*