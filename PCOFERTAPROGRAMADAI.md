# 📊 Tabela: PCOFERTAPROGRAMADAI

### Estrutura de Colunas e Restrições

             Tabela        Coluna  Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOFERTAPROGRAMADAI     CODFILIAL   VARCHAR2(2)                                                     Código da Filial.            OPERACIONAL                        —
PCOFERTAPROGRAMADAI     CODOFERTA   NUMBER(6,0)                                                     Código da Oferta.    CHAVE PRIMÁRIA (PK)                        —
PCOFERTAPROGRAMADAI       CODITEM   NUMBER(6,0)                                                       Código do Item.    CHAVE PRIMÁRIA (PK)                        —
PCOFERTAPROGRAMADAI   CODAUXILIAR  NUMBER(16,0)                                                  Código da Embalagem.            OPERACIONAL                        —
PCOFERTAPROGRAMADAI      VLOFERTA  NUMBER(18,6)                                                      Valor da oferta.            OPERACIONAL                        —
PCOFERTAPROGRAMADAI  MOTIVOOFERTA  VARCHAR2(60)                                                      Motivo da oferta            OPERACIONAL                        —
PCOFERTAPROGRAMADAI DTEMISSAOETIQ          DATE                                Data da emissão de etiqueta da oferta.            OPERACIONAL                        —
PCOFERTAPROGRAMADAI    QTMAXVENDA  NUMBER(10,3)            Quantidade máxima do item em oferta para cada cupom fiscal            OPERACIONAL                        —
PCOFERTAPROGRAMADAI CODOFERTAORIG   NUMBER(6,0)                         Códito da oferta a qual o item obteve o preço            OPERACIONAL                        —
PCOFERTAPROGRAMADAI   QTMAXOFERTA  NUMBER(22,8)                               Quantidade Máxima do produto em oferta.            OPERACIONAL                        —
PCOFERTAPROGRAMADAI QTVENDAOFERTA  NUMBER(22,8)                              Quantidade de produto vendidos na oferta            OPERACIONAL                        —
PCOFERTAPROGRAMADAI  VLOFERTAATAC  NUMBER(18,6)                                                  Valor oferta Atacado            OPERACIONAL                        —
PCOFERTAPROGRAMADAI       CODPROD   NUMBER(6,0)                                                     Código do rpdouto            OPERACIONAL                        —
PCOFERTAPROGRAMADAI  RECOMPOSICAO   VARCHAR2(1)                                             Porduto é de recomposição            OPERACIONAL                        —
PCOFERTAPROGRAMADAI        MOTIVO VARCHAR2(500)                                  Observação do motivo da recomposição            OPERACIONAL                        —
PCOFERTAPROGRAMADAI  DATAEXCLUSAO          DATE Define a data que o item foi excluído devido a alteração do seu preço            OPERACIONAL                        —
PCOFERTAPROGRAMADAI     DTALTERC5  TIMESTAMP(6)                                                     Data de alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*