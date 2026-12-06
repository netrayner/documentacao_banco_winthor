# 📊 Tabela: PCLOGINVENTARIOWMS

### Estrutura de Colunas e Restrições

            Tabela         Coluna Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGINVENTARIOWMS      CODFILIAL  VARCHAR2(2)                                     Código da filial.            OPERACIONAL                        —
PCLOGINVENTARIOWMS CODPARAMINVENT NUMBER(10,0) Código do parâmetro usado na montagem do inventário..            OPERACIONAL                        —
PCLOGINVENTARIOWMS      NUMINVENT NUMBER(10,0)                                 Número do inventário.            OPERACIONAL                        —
PCLOGINVENTARIOWMS    CODENDERECO NUMBER(10,0)                                   Código do endereço.            OPERACIONAL                        —
PCLOGINVENTARIOWMS          QTANT NUMBER(20,8)                                  Quantidade anterior.            OPERACIONAL                        —
PCLOGINVENTARIOWMS       QTINVENT NUMBER(20,8)                              Quantidade inventariada.            OPERACIONAL                        —
PCLOGINVENTARIOWMS       DTVALANT         DATE                            Data de validade anterior.            OPERACIONAL                        —
PCLOGINVENTARIOWMS    DTVALINVENT         DATE                        Data de validade inventariada.            OPERACIONAL                        —
PCLOGINVENTARIOWMS        CODPROD NUMBER(10,0)             Indica o código do produto do inventário.            OPERACIONAL                        —
PCLOGINVENTARIOWMS        NUMLOTE VARCHAR2(15)                Indica o número do lote de inventário.            OPERACIONAL                        —
PCLOGINVENTARIOWMS         VERSAO    NVARCHAR2                                     IVERSAO DA ROTINA            OPERACIONAL                        —
PCLOGINVENTARIOWMS      CODROTINA  NUMBER(6,0)                                      CODIGO DA ROTINA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*