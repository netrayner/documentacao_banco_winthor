# 📊 Tabela: PCDOCELETRONICOECF

### Estrutura de Colunas e Restrições

            Tabela              Coluna Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCELETRONICOECF           CODFILIAL  VARCHAR2(2)            Código Filial            OPERACIONAL                        —
PCDOCELETRONICOECF           CODFUNCCX  NUMBER(8,0)       Código Funcionário            OPERACIONAL                        —
PCDOCELETRONICOECF                DATA         DATE                     Data            OPERACIONAL                        —
PCDOCELETRONICOECF           EXPORTADO  VARCHAR2(1)                Exportado            OPERACIONAL                        —
PCDOCELETRONICOECF            NUMCAIXA  NUMBER(4,0)          Número do Caixa            OPERACIONAL                        —
PCDOCELETRONICOECF           NUMPEDECF NUMBER(10,0)          Núm. Pedido ECF            OPERACIONAL                        —
PCDOCELETRONICOECF       NUMSERIEEQUIP VARCHAR2(30)   Núm. Serie Equipamento            OPERACIONAL                        —
PCDOCELETRONICOECF             XMLNFCE         CLOB           XML venda NFCE            OPERACIONAL                        —
PCDOCELETRONICOECF       NUMTRANSVENDA NUMBER(10,0)        Núm. de transação            OPERACIONAL                        —
PCDOCELETRONICOECF XMLNFCECANCELAMENTO         CLOB XML De cancelamento NFCE            OPERACIONAL                        —
PCDOCELETRONICOECF        DTEXPORTACAO         DATE                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*