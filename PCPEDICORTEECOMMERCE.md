# 📊 Tabela: PCPEDICORTEECOMMERCE

### Estrutura de Colunas e Restrições

              Tabela         Coluna Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDICORTEECOMMERCE             ID NUMBER(10,0)                        Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCPEDICORTEECOMMERCE         NUMPED NUMBER(10,0)                      Número do pedido no winthor            OPERACIONAL                        —
PCPEDICORTEECOMMERCE      NUMPEDWEB NUMBER(10,0)                   Número do pedido no e-commerce            OPERACIONAL                        —
PCPEDICORTEECOMMERCE      CODFILIAL  VARCHAR2(2)                      Código da filial no winthor            OPERACIONAL                        —
PCPEDICORTEECOMMERCE        CODPROD  NUMBER(6,0)                                Código do produto            OPERACIONAL                        —
PCPEDICORTEECOMMERCE           TIPO  VARCHAR2(1)          Tipo de alteração no pedido (I, A ou E)            OPERACIONAL                        —
PCPEDICORTEECOMMERCE             QT NUMBER(18,6)                     Quantidade do item do pedido            OPERACIONAL                        —
PCPEDICORTEECOMMERCE         PVENDA NUMBER(18,6)                           Preço de venda do item            OPERACIONAL                        —
PCPEDICORTEECOMMERCE PVENDAORIGINAL NUMBER(18,6)      Preço de venda original, antes da alteração            OPERACIONAL                        —
PCPEDICORTEECOMMERCE    DTALTERACAO         DATE                                Data da alteração            OPERACIONAL                        —
PCPEDICORTEECOMMERCE       SITUACAO  VARCHAR2(1) Situação (S/N), enviado para o e-commerce ou não            OPERACIONAL                        —
PCPEDICORTEECOMMERCE        CAPTURA  VARCHAR2(2)                  Indica se registro é de captura            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*