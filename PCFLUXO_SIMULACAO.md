# 📊 Tabela: PCFLUXO_SIMULACAO

### Estrutura de Colunas e Restrições

           Tabela            Coluna  Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFLUXO_SIMULACAO       DATAEMISSAO          DATE                      Data de emissão            OPERACIONAL                        —
PCFLUXO_SIMULACAO        VLARECEBER  NUMBER(14,2)                      Valor a receber            OPERACIONAL                        —
PCFLUXO_SIMULACAO          VLAPAGAR  NUMBER(14,2)                        Valor a pagar            OPERACIONAL                        —
PCFLUXO_SIMULACAO HISTORICO_RECEBER VARCHAR2(200) Histórico do fluxo no dia especifico            OPERACIONAL                        —
PCFLUXO_SIMULACAO   HISTORICO_PAGAR VARCHAR2(200) Histórico do fluxo no dia especifico            OPERACIONAL                        —
PCFLUXO_SIMULACAO         CODFILIAL   VARCHAR2(2)                     Código da Filial            OPERACIONAL                        —
PCFLUXO_SIMULACAO      CODSIMULACAO  NUMBER(10,0)                     Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCFLUXO_SIMULACAO          DATAVENC          DATE                   Data de vencimento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*