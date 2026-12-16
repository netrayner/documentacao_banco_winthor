# 📊 Tabela: PCFLUXO_SIMULACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| VLARECEBER | NUMBER(14,2) | Valor a receber | OPERACIONAL | — |
| VLAPAGAR | NUMBER(14,2) | Valor a pagar | OPERACIONAL | — |
| HISTORICO_RECEBER | VARCHAR2(200) | Histórico do fluxo no dia especifico | OPERACIONAL | — |
| HISTORICO_PAGAR | VARCHAR2(200) | Histórico do fluxo no dia especifico | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODSIMULACAO | NUMBER(10,0) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| DATAVENC | DATE | Data de vencimento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
