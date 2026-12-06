# 📊 Tabela: PCINTEGRACAOINVENTWMS

### Estrutura de Colunas e Restrições

               Tabela            Coluna  Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOINVENTWMS     IDENTIFICADOR VARCHAR2(265)                                   Identificador            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS         NUMINVENT   NUMBER(8,0)                       Numero inventario Winthor            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS           CODPROD   NUMBER(6,0)                               Código de produto            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS           NUMLOTE  VARCHAR2(20)                                  Numero do lote            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS             QTWMS  NUMBER(22,8)              Quantidade total do produto no wms            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS             DTVAL          DATE                                Data de validade            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS         CODFILIAL   VARCHAR2(2)                                Código da Filial            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS       QTAVARIAWMS  NUMBER(20,6)                      Quantidade avariada no wms            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS    QTBLOQUEADAWMS  NUMBER(20,6)                     Quantidade bloqueada no wms            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS      DTINTEGRACAO          DATE                              Data de integração            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS     DTATUALIZACAO          DATE               Data de atualização do inventario            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS     ATUALIZARITEM   VARCHAR2(1)     Informa se o item foi atualizado no Winthor            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS STATUSATUALIZACAO  VARCHAR2(60)                   Status da atualização do item            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS             CUSTO  NUMBER(18,6)                 Custo do Produto na atualização            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS         QTWINTHOR  NUMBER(22,8)            Quantidade no Winthor na atualização            OPERACIONAL                        —
PCINTEGRACAOINVENTWMS     QTDISPWINTHOR  NUMBER(22,8) Quantidade disponível no winthor na atualização            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*