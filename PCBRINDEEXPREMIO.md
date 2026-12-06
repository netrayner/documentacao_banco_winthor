# 📊 Tabela: PCBRINDEEXPREMIO

### Estrutura de Colunas e Restrições

          Tabela                Coluna Tipo/Tamanho                                                                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBRINDEEXPREMIO               CODBREX  NUMBER(6,0)                                                                                                         Código da campanha.    CHAVE PRIMÁRIA (PK)                        —
PCBRINDEEXPREMIO               CODPROD  NUMBER(6,0)                                                                                              Código do produto em campanha.    CHAVE PRIMÁRIA (PK)                        —
PCBRINDEEXPREMIO                    QT NUMBER(18,6)                                                                                          Quantidade do produto em campanha.            OPERACIONAL                        —
PCBRINDEEXPREMIO            GRUPOREGRA  NUMBER(6,0)                                                                                                   Código do grupo da regra.    CHAVE PRIMÁRIA (PK)                        —
PCBRINDEEXPREMIO          QTMAXBRINDES NUMBER(18,6)                                                                                               Quantidade máxima de brindes.            OPERACIONAL                        —
PCBRINDEEXPREMIO         QTBRINDESDISP NUMBER(18,6)                                                                                        Quantidade disponivel para o brinde.            OPERACIONAL                        —
PCBRINDEEXPREMIO        ACEITAMULTIPLO  VARCHAR2(1) S/"N", determina se a campanha irá multiplicar os brindes conforme a quantidade de vezes em que o pedido atender as regras.            OPERACIONAL                        —
PCBRINDEEXPREMIO         QTMAXMULTIPLO  NUMBER(6,0)                                                                                                   Quantida máxima multiplo.            OPERACIONAL                        —
PCBRINDEEXPREMIO SUBSTBRINDEPORSIMILAR  VARCHAR2(1)          "S"/"N", determina se a campanha poderá substituir o brinde por produto similar caso não possua estoque para este.            OPERACIONAL                        —
PCBRINDEEXPREMIO       QTMAXBRINDESCLI NUMBER(18,6)                                                                                 Qtde máx. de brindes para cliente por item.            OPERACIONAL                        —
PCBRINDEEXPREMIO    QTMAXBRINDESSUPERV NUMBER(18,6)                                                                                 Quantidade máxima de brindes por Supervisor            OPERACIONAL                        —
PCBRINDEEXPREMIO       QTMAXBRINDESRCA NUMBER(18,6)                                                                                        Quantidade máxima de brindes por RCA            OPERACIONAL                        —
PCBRINDEEXPREMIO          CODFILIALEMB  VARCHAR2(2)                                                                              Código filial da embalagem usada para o brinde            OPERACIONAL                        —
PCBRINDEEXPREMIO           CODAUXILIAR NUMBER(20,0)                                                                            Código auxiliar da embalagem usada para o brinde            OPERACIONAL                        —
PCBRINDEEXPREMIO            DTMXSALTER         DATE                                                                                                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*