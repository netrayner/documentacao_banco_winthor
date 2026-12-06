# 📊 Tabela: PCINTEGRACAOWMSSAASITEM

### Estrutura de Colunas e Restrições

                 Tabela        Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWMSSAASITEM NUMDOCWMSSAAS NUMBER(14,0) Número do documento integrado no WMS Saas            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM       CODPROD  NUMBER(6,0)                         Código do produto            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM        QTORIG NUMBER(20,6)          Quantidade original do documento            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM            QT NUMBER(20,6)                   Quantidade do documento            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM    QTSEPARADA NUMBER(20,6)               Quantidade separada do item            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM     QTCORTADA NUMBER(20,6)                Quantidade cortada do item            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM       NUMLOTE VARCHAR2(15)                            Número do lote            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM        NUMSEQ NUMBER(20,0)               Número de sequencia do item            OPERACIONAL                        —
PCINTEGRACAOWMSSAASITEM    DTVALIDADE         DATE                          Data de validade            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*