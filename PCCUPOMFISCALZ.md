# 📊 Tabela: PCCUPOMFISCALZ

### Estrutura de Colunas e Restrições

        Tabela                Coluna  Tipo/Tamanho                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCUPOMFISCALZ             DTEMISSAO          DATE                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALZ                NUMECF   NUMBER(4,0)                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALZ              NUMSERIE  VARCHAR2(30)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ                MODELO  VARCHAR2(10)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ        NUMCUPOMINICIO   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ           NUMCUPOMFIM   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ           NUMREDUCAOZ   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ              GTINICIO  NUMBER(16,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ               GTFINAL  NUMBER(16,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ           NUMREINICIO   NUMBER(3,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ             CODFILIAL   VARCHAR2(2)                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCUPOMFISCALZ            VLCONTABIL  NUMBER(12,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ               NUMMAPA  NUMBER(10,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ             EXPORTADO   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ          DTEXPORTACAO          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ        NUMCAIXAFISCAL   NUMBER(4,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ    IMPORTADOSERVPRINC   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ DTIMPORTACAOSERVPRINC          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ   DTEXPORTACAOSERVINT          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ      EXPORTADOSERVINT   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCCUPOMFISCALZ           SITUACAONFP  VARCHAR2(10)                                                  Indica a situação da NFP.            OPERACIONAL                        —
PCCUPOMFISCALZ          PROTOCOLONFP  VARCHAR2(20)                                          Indica o numero do protocolo NFP.            OPERACIONAL                        —
PCCUPOMFISCALZ             DTHORANFP          DATE                              Indica a data e hora recebimento arquivo NFP.            OPERACIONAL                        —
PCCUPOMFISCALZ            ARQUIVONFP  VARCHAR2(20)                                              Indica o nome do arquivo NFP.            OPERACIONAL                        —
PCCUPOMFISCALZ          MODOENVIONFP   VARCHAR2(1) Indica o modo de envio da redução para o SEFAZ - [P]Produção [V]Validação.            OPERACIONAL                        —
PCCUPOMFISCALZ                NUMGNF   NUMBER(8,0)                                     Contador geral de operação não fiscal.            OPERACIONAL                        —
PCCUPOMFISCALZ                NUMGRG   NUMBER(8,0)                                     Contador geral de relatório gerencial.            OPERACIONAL                        —
PCCUPOMFISCALZ                NUMCDC   NUMBER(8,0)                              Contador de comprovante de crédito ou débito.            OPERACIONAL                        —
PCCUPOMFISCALZ         DTHORAEMISSAO          DATE                                                    Data e hora da emissão.            OPERACIONAL                        —
PCCUPOMFISCALZ           REENVIARNFP   VARCHAR2(1)                                                              Reenviar NFP.            OPERACIONAL                        —
PCCUPOMFISCALZ                OBSNFP VARCHAR2(800)                                                                   OBS NFP.            OPERACIONAL                        —
PCCUPOMFISCALZ                 VLNFP  NUMBER(18,6)                                                      Indica o valor do NFP            OPERACIONAL                        —
PCCUPOMFISCALZ            ASSINATURA VARCHAR2(255)                                                                Código Md-5            OPERACIONAL                        —
PCCUPOMFISCALZ                NUMCOO   NUMBER(8,0)                                                              Número do COO            OPERACIONAL                        —
PCCUPOMFISCALZ            VENDABRUTA  NUMBER(18,2)                                                                VENDA BRUTA            OPERACIONAL                        —
PCCUPOMFISCALZ      DIRETORIOGERACAO VARCHAR2(400)                                        Diretório onde foi gerado o Arquivo            OPERACIONAL                        —
PCCUPOMFISCALZ           NOMEARQUIVO  VARCHAR2(20)                                                     Nome do arquivo gerado            OPERACIONAL                        —
PCCUPOMFISCALZ                 COORZ  NUMBER(10,0)                                                 NUMERO DE COO DA REDUCAO Z            OPERACIONAL                        —
PCCUPOMFISCALZ            ROTINALANC  VARCHAR2(48)                                             ROTINA QUE GRAVOU A INFORMACAO            OPERACIONAL                        —
PCCUPOMFISCALZ             CONFERIDO   VARCHAR2(1)                                Informar se a redução Z foi coferida ou não            OPERACIONAL                        —
PCCUPOMFISCALZ             DESCISSQN       CHAR(1)                                            Indicador de desconto ISSQN PAF            OPERACIONAL                        —
PCCUPOMFISCALZ                MD5PAF VARCHAR2(200)                                          Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCCUPOMFISCALZ           HORAEMISSAO  VARCHAR2(20)                                                  Hora de emissao redução Z            OPERACIONAL                        —
PCCUPOMFISCALZ         NUMUSUARIOECF   NUMBER(4,0)                                          Numero de ordem do usuario do ecf            OPERACIONAL                        —
PCCUPOMFISCALZ              NUMCAIXA   NUMBER(4,0)                                                            Número do caixa            OPERACIONAL                        —
PCCUPOMFISCALZ   NUMEROORDEMOPERACAO   NUMBER(8,0)                                        Número contador de operações da ecf            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*