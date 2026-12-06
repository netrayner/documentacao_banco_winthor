# 📊 Tabela: PCINUTILIZACAONFCE

### Estrutura de Colunas e Restrições

            Tabela                Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINUTILIZACAONFCE             CODFILIAL   VARCHAR2(6)                             Código Filial    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZACAONFCE   DTHORAPROCESSAMENTO          DATE                     Data do processamento            OPERACIONAL                        —
PCINUTILIZACAONFCE         JUSTIFICATIVA VARCHAR2(256)             Justificativa da inutilização            OPERACIONAL                        —
PCINUTILIZACAONFCE        NUMNOTAINICIAL  NUMBER(10,0)                        Nº da nota Inicial    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZACAONFCE          NUMNOTAFINAL  NUMBER(10,0)                          Nº da Nota final    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZACAONFCE                   ANO   NUMBER(6,0)                                       Ano    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZACAONFCE            CODUSUARIO   NUMBER(8,0)                         Código do usuário            OPERACIONAL                        —
PCINUTILIZACAONFCE PROTOCOLOINUTILIZACAO  VARCHAR2(20)           Nº do protocolo da inutiilzação            OPERACIONAL                        —
PCINUTILIZACAONFCE              AMBIENTE   VARCHAR2(1)         Ambiente do envio da inutilização            OPERACIONAL                        —
PCINUTILIZACAONFCE                  DATA          DATE                Data da inutilizacao NFCe.            OPERACIONAL                        —
PCINUTILIZACAONFCE              NUMCAIXA   NUMBER(4,0)                           numero do caixa            OPERACIONAL                        —
PCINUTILIZACAONFCE                 SERIE   VARCHAR2(6)                Série vinculada a um caixa    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZACAONFCE             EXPORTADO   VARCHAR2(1) Indica se o registro foi exportado (S/N).            OPERACIONAL                        —
PCINUTILIZACAONFCE               POSICAO   VARCHAR2(1)           Posição/status da inutilização.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*