# 📊 Tabela: PCBENEFIC

### Estrutura de Colunas e Restrições

   Tabela          Coluna Tipo/Tamanho                                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFIC          NUMPED NUMBER(10,0)                                                                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCBENEFIC       CODFILIAL  VARCHAR2(2)                                                                                                    Sem descrição            OPERACIONAL                        —
PCBENEFIC            DATA         DATE                                                                                                    Sem descrição            OPERACIONAL                        —
PCBENEFIC        CODCONTA NUMBER(10,0)                                                                                                    Sem descrição            OPERACIONAL                        —
PCBENEFIC       HISTORICO VARCHAR2(40)                                                                                                    Sem descrição            OPERACIONAL                        —
PCBENEFIC       CODFORNEC  NUMBER(6,0)                                                                                                    Sem descrição            OPERACIONAL                        —
PCBENEFIC           DTFAT         DATE                                      Indica a data e hora do Faturamento do Pedido de Beneficiamento.             OPERACIONAL                        —
PCBENEFIC      CODFUNCFAT  NUMBER(8,0)                    Matrícula do Funcionário responsável pelo Faturamento do Pedido de Beneficiamento.             OPERACIONAL                        —
PCBENEFIC          PRAZO1  NUMBER(4,0) Campo para armazenar o prazo de pagamento para geração do contas a pagar na entrade de beneficiamento             OPERACIONAL                        —
PCBENEFIC CODFILIALTRANSF  VARCHAR2(2)                                             Filial para transferência do estoque do produto de origem.            OPERACIONAL                        —
PCBENEFIC        TIPOLANC  VARCHAR2(2)                                                                                     Tipo de lançamento            OPERACIONAL                        —
PCBENEFIC          STATUS  VARCHAR2(1)                                                                               Status Aberto ou Fechado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*