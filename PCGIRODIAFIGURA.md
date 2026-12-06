# 📊 Tabela: PCGIRODIAFIGURA

### Estrutura de Colunas e Restrições

         Tabela                        Coluna  Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGIRODIAFIGURA                        CODIGO   NUMBER(6,0)                                         Código da figura    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIAFIGURA                     DESCRICAO VARCHAR2(250)                                      Descrição da figura            OPERACIONAL                        —
PCGIRODIAFIGURA                    CODPERIODO   NUMBER(6,0)                                        Código do período            OPERACIONAL                        —
PCGIRODIAFIGURA                          PICO  NUMBER(18,6)                                       Percentaul de pico            OPERACIONAL                        —
PCGIRODIAFIGURA                          VALE  NUMBER(18,6)                                       Percentual de vale            OPERACIONAL                        —
PCGIRODIAFIGURA              USATRANSFERENCIA   VARCHAR2(1)                            Usa registro de transferência            OPERACIONAL                        —
PCGIRODIAFIGURA                        USAKIT   VARCHAR2(1)                           Usa registro de kit / produção            OPERACIONAL                        —
PCGIRODIAFIGURA                      USAFALTA   VARCHAR2(1)                           Usa registro de falta na venda            OPERACIONAL                        —
PCGIRODIAFIGURA                   TIPOESTOQUE   VARCHAR2(1)                                          Tipo do estoque            OPERACIONAL                        —
PCGIRODIAFIGURA                    DTCADASTRO          DATE                                         Data de cadastro            OPERACIONAL                        —
PCGIRODIAFIGURA                 CODUSUARIOCAD   NUMBER(8,0)                          Código do usuário que cadastrou            OPERACIONAL                        —
PCGIRODIAFIGURA                   DTALTERACAO          DATE                                        Data de alteração            OPERACIONAL                        —
PCGIRODIAFIGURA                 CODUSUARIOALT   NUMBER(8,0)                            Código do usuário que alterou            OPERACIONAL                        —
PCGIRODIAFIGURA  USATRANSFERENCIAFILIALRETIRA   VARCHAR2(1)  Usa transferência de filial retira para calculo do giro            OPERACIONAL                        —
PCGIRODIAFIGURA USATRANSFERENCIAFILIALVIRTUAL   VARCHAR2(1) Usa transferência de filial virtual para calculo do giro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*