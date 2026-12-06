# 📊 Tabela: PCBAIRRODELIV

### Estrutura de Colunas e Restrições

       Tabela         Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBAIRRODELIV         CODIGO   NUMBER(6,0)                   Codigo sequencial do bairro    CHAVE PRIMÁRIA (PK)                        —
PCBAIRRODELIV         BAIRRO VARCHAR2(150)                     Nome do bairro de entrega            OPERACIONAL                        —
PCBAIRRODELIV      CODFILIAL   VARCHAR2(2)                              Código da Filial            OPERACIONAL                        —
PCBAIRRODELIV      CODCIDADE   NUMBER(6,0)                              Código da Cidade            OPERACIONAL                        —
PCBAIRRODELIV             UF   VARCHAR2(2)                                            UF            OPERACIONAL                        —
PCBAIRRODELIV    VLTXENTREGA   NUMBER(7,2)                      Valor da Taxa de Entrega            OPERACIONAL                        —
PCBAIRRODELIV         STATUS   VARCHAR2(1)                        A - Ativo; I - Inativo            OPERACIONAL                        —
PCBAIRRODELIV      DTINATIVO          DATE             Data que o cadastro foi inativado            OPERACIONAL                        —
PCBAIRRODELIV CODFUNCINATIVO   NUMBER(6,0) Código do Funcionário que inativou o cadastro            OPERACIONAL                        —
PCBAIRRODELIV  MOTIVOINATIVO  VARCHAR2(60)                          Motivo da inativação            OPERACIONAL                        —
PCBAIRRODELIV      DTALTERC5  TIMESTAMP(6)                             Data de alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*