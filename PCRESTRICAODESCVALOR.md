# 📊 Tabela: PCRESTRICAODESCVALOR

### Estrutura de Colunas e Restrições

              Tabela           Coluna Tipo/Tamanho                                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAODESCVALOR CODRESTRICAODESC NUMBER(10,0)                                  Código da restrição de desconto por valor de pedido.    CHAVE PRIMÁRIA (PK)                        —
PCRESTRICAODESCVALOR        CODFILIAL  VARCHAR2(2)                                                          Código da Filial (opcional).            OPERACIONAL                        —
PCRESTRICAODESCVALOR        NUMREGIAO  NUMBER(4,0)                                                          Número da Região (opcional).            OPERACIONAL                        —
PCRESTRICAODESCVALOR          CODPROD  NUMBER(6,0)                                                                    Código do Produto.            OPERACIONAL                        —
PCRESTRICAODESCVALOR  CODFUNCCADASTRO  NUMBER(8,0)          Código do funcionário que criou a restrição de desconto por valor de pedido.            OPERACIONAL                        —
PCRESTRICAODESCVALOR       DTCADASTRO         DATE                                     Data de criação da restrição: gravar data e hora.            OPERACIONAL                        —
PCRESTRICAODESCVALOR  CODFUNCULTALTER  NUMBER(8,0) Código do último funcionário que alterou a restrição de desconto por valor de pedido.            OPERACIONAL                        —
PCRESTRICAODESCVALOR       DTULTALTER         DATE                Data da última alteração na restrição de desconto por valor de pedido.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*