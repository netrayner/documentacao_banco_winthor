# 📊 Tabela: PCWMSOUTPUTDET

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSOUTPUTDET            TIPO      CHAR(1)         Tipo do documento            OPERACIONAL                        —
PCWMSOUTPUTDET          NUMERO NUMBER(10,0)       Número do documento            OPERACIONAL                        —
PCWMSOUTPUTDET         CODPROD  NUMBER(6,0)         Código do produto            OPERACIONAL                        —
PCWMSOUTPUTDET          CODCLI  NUMBER(6,0)         Código do cliente            OPERACIONAL                        —
PCWMSOUTPUTDET       CODFORNEC  NUMBER(6,0)      Código do fornecedor            OPERACIONAL                        —
PCWMSOUTPUTDET       CODFILIAL  VARCHAR2(2)          Código da filial            OPERACIONAL                        —
PCWMSOUTPUTDET      QTSEPARADA NUMBER(20,6)       Quantidade separada            OPERACIONAL                        —
PCWMSOUTPUTDET      QTRECEBIDA NUMBER(20,6)       Quantidade recebida            OPERACIONAL                        —
PCWMSOUTPUTDET        QTAVARIA NUMBER(20,6)       Quantidade avariada            OPERACIONAL                        —
PCWMSOUTPUTDET         QTCORTE NUMBER(20,6)        Quantidade cortada            OPERACIONAL                        —
PCWMSOUTPUTDET       DTEMISSAO         DATE           Data da emissão            OPERACIONAL                        —
PCWMSOUTPUTDET        SEMAFORO  NUMBER(2,0)        Status do registro            OPERACIONAL                        —
PCWMSOUTPUTDET DTPROCESSAMENTO         DATE Data último processamento            OPERACIONAL                        —
PCWMSOUTPUTDET         NUMLOTE VARCHAR2(20)            Número do lote            OPERACIONAL                        —
PCWMSOUTPUTDET           NUMOS NUMBER(10,0)            Número da o.s.            OPERACIONAL                        —
PCWMSOUTPUTDET       NUMPALETE  NUMBER(6,0)          Número do palete            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*