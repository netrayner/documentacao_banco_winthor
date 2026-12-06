# 📊 Tabela: PCVENDASATFISCAL

### Estrutura de Colunas e Restrições

          Tabela            Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVENDASATFISCAL             CHAVE  VARCHAR2(80)              CHAVE SAT DO CLIENTE    CHAVE PRIMÁRIA (PK)                        —
PCVENDASATFISCAL          NUMCUPOM  NUMBER(10,0)                      NRO DO CUPOM    CHAVE PRIMÁRIA (PK)                        —
PCVENDASATFISCAL          SITUACAO VARCHAR2(200)                 SITUAÇÃO NA SEFAZ            OPERACIONAL                        —
PCVENDASATFISCAL         DTEMISSAO          DATE          DATA DE EMISSAO DO CUPOM            OPERACIONAL                        —
PCVENDASATFISCAL             VALOR  NUMBER(22,6)                    VALOR DO CUPOM            OPERACIONAL                        —
PCVENDASATFISCAL          ERROSCFE VARCHAR2(500)         MENSAGEM DE ERRO DA SEFAZ            OPERACIONAL                        —
PCVENDASATFISCAL           NUMLOTE  VARCHAR2(30)              NRO DO LOTE DE ENVIO            OPERACIONAL                        —
PCVENDASATFISCAL    NUMCAIXAFISCAL  NUMBER(10,0)               NRO DO CAIXA FISCAL            OPERACIONAL                        —
PCVENDASATFISCAL     NUMSERIEEQUIP  VARCHAR2(30)       NRO DE SERIE DO EQUIPTO SAT    CHAVE PRIMÁRIA (PK)                        —
PCVENDASATFISCAL         CODFILIAL   VARCHAR2(3)          FILIAL DE VENDA DO CUPOM            OPERACIONAL                        —
PCVENDASATFISCAL STATUSCONCILIACAO VARCHAR2(100) STATUS DO PROCESSO DE CONCILIAÇÃO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*