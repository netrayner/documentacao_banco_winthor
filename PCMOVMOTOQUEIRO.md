# 📊 Tabela: PCMOVMOTOQUEIRO

### Estrutura de Colunas e Restrições

         Tabela            Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVMOTOQUEIRO            NUMPED  NUMBER(10,0)                   Número do pedido    CHAVE PRIMÁRIA (PK)                        —
PCMOVMOTOQUEIRO     CODMOTOQUEIRO  NUMBER(10,0)               Código do motoqueiro    CHAVE PRIMÁRIA (PK)                        —
PCMOVMOTOQUEIRO        CODVEICULO  NUMBER(10,0)                  Código do veículo            OPERACIONAL                        —
PCMOVMOTOQUEIRO CODTRANSPORTADORA  NUMBER(10,0)                Cód. Transportadora    CHAVE PRIMÁRIA (PK)                        —
PCMOVMOTOQUEIRO   CODBAIRROORIGEM  NUMBER(10,0)                      Bairro origem            OPERACIONAL                        —
PCMOVMOTOQUEIRO  CODBAIRRODESTINO  NUMBER(10,0)                     Bairro destino            OPERACIONAL                        —
PCMOVMOTOQUEIRO     VLTAXAENTREGA  NUMBER(18,6)           Valor da taxa de entrega            OPERACIONAL                        —
PCMOVMOTOQUEIRO           DTSAIDA          DATE        Data de saida do motoqueiro            OPERACIONAL                        —
PCMOVMOTOQUEIRO         KMINICIAL  NUMBER(18,6)               Kilometragem inicial            OPERACIONAL                        —
PCMOVMOTOQUEIRO    HISTORICOSAIDA VARCHAR2(300)                 Historico de saida            OPERACIONAL                        —
PCMOVMOTOQUEIRO         DTRETORNO          DATE                    Data de retorno            OPERACIONAL                        —
PCMOVMOTOQUEIRO           KMFINAL  NUMBER(18,6)                 Kilometragem final            OPERACIONAL                        —
PCMOVMOTOQUEIRO  HISTORICORETORNO VARCHAR2(300)               Historico de retorno            OPERACIONAL                        —
PCMOVMOTOQUEIRO         CODFILIAL   VARCHAR2(2)                   Filial do pedido            OPERACIONAL                        —
PCMOVMOTOQUEIRO  PERCPARTICIPACAO  NUMBER(18,6) % Participação da empresa no frete            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*