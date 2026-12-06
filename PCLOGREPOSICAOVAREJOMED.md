# 📊 Tabela: PCLOGREPOSICAOVAREJOMED

### Estrutura de Colunas e Restrições

                 Tabela           Coluna  Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGREPOSICAOVAREJOMED        CODFILIAL   VARCHAR2(2)  Código da Filial Origem    CHAVE PRIMÁRIA (PK)                        —
PCLOGREPOSICAOVAREJOMED CODFILIALDESTINO   VARCHAR2(2) Código da Filial Destino    CHAVE PRIMÁRIA (PK)                        —
PCLOGREPOSICAOVAREJOMED   DATAPROCAGENDA          DATE    Data de Processamento    CHAVE PRIMÁRIA (PK)                        —
PCLOGREPOSICAOVAREJOMED       CODFUNCGER   NUMBER(8,0)  Matrícula da execução\t            OPERACIONAL                        —
PCLOGREPOSICAOVAREJOMED         MENSAGEM VARCHAR2(240)         Mensagem de Logx            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*