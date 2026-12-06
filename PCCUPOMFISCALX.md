# 📊 Tabela: PCCUPOMFISCALX

### Estrutura de Colunas e Restrições

        Tabela                Coluna  Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCUPOMFISCALX                CODIGO   NUMBER(3,0)                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALX                  DATA          DATE                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALX                NUMECF   NUMBER(4,0)                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALX             SITTRIBUT   VARCHAR2(4)                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX                 VALOR  NUMBER(12,2)                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX             CODFILIAL   VARCHAR2(2)                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALX             EXPORTADO   VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX          DTEXPORTACAO          DATE                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX        NUMCAIXAFISCAL   NUMBER(4,0)                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX      EXPORTADOSERVINT   VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX   DTEXPORTACAOSERVINT          DATE                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX DTIMPORTACAOSERVPRINC          DATE                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX    IMPORTADOSERVPRINC   VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALX           VALORMOVECF  NUMBER(14,2)       Valor para operações não-fiscais.            OPERACIONAL                        —
PCCUPOMFISCALX              NUMSERIE  VARCHAR2(30) Indica o número de série do equipamento            OPERACIONAL                        —
PCCUPOMFISCALX            ASSINATURA VARCHAR2(255)                             Código Md-5            OPERACIONAL                        —
PCCUPOMFISCALX               POSICAO   VARCHAR2(7)                        Posição aliquota            OPERACIONAL                        —
PCCUPOMFISCALX           NUMREDUCAOZ   NUMBER(6,0)                       Número da redução            OPERACIONAL                        —
PCCUPOMFISCALX            ROTINALANC  VARCHAR2(48)          ROTINA QUE GRAVOU A INFORMACAO            OPERACIONAL                        —
PCCUPOMFISCALX                MD5PAF VARCHAR2(200)       Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCCUPOMFISCALX              NUMCAIXA   NUMBER(4,0)                         Número do caixa            OPERACIONAL                        —
PCCUPOMFISCALX   NUMEROORDEMOPERACAO   NUMBER(8,0)     Número contador de operações da ecf            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*