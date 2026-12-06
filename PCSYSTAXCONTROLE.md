# 📊 Tabela: PCSYSTAXCONTROLE

### Estrutura de Colunas e Restrições

          Tabela               Coluna Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSYSTAXCONTROLE          CODCONTROLE  NUMBER(7,0)                           CÓDIGO SEQUENCIAL DE CONTROLE    CHAVE PRIMÁRIA (PK)                        —
PCSYSTAXCONTROLE           ID_CENARIO  VARCHAR2(7)                                           ID DO CENARIO            OPERACIONAL                        —
PCSYSTAXCONTROLE             COD_PROD  NUMBER(7,0)                                       CÓDIGO DO PRODUTO            OPERACIONAL                        —
PCSYSTAXCONTROLE       ORIGEM_PRODUTO  VARCHAR2(3)                                       ORIGEM DO PRODUTO            OPERACIONAL                        —
PCSYSTAXCONTROLE               STATUS  VARCHAR2(1)            STATUS DO REGISTRO. I-INICIADO; F-FINALIZADO            OPERACIONAL                        —
PCSYSTAXCONTROLE PONTEIRO_ATUALIZACAO VARCHAR2(50) Ponteiro de atualização dos produtos tributados Cockpit            OPERACIONAL                        —
PCSYSTAXCONTROLE            DT_INSERT         DATE                             DATA DE INSEÇÃO DO REGISTRO            OPERACIONAL                        —
PCSYSTAXCONTROLE            DT_UPDATE         DATE                         DATA DE ATUALIZAÇÃO DO REGISTRO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*