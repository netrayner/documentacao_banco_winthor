# 📊 Tabela: PCAPURACAOICMSPARTILHA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial da apuração | CHAVE PRIMÁRIA (PK) | — |
| DATAINI | DATE | Data Inicial do período, conforme rotina | CHAVE PRIMÁRIA (PK) | — |
| DATAFIM | DATE | Data Final do período, conforme rotina | CHAVE PRIMÁRIA (PK) | — |
| UFORIGDEST | VARCHAR2(2) | UF Origem/Destino | CHAVE PRIMÁRIA (PK) | — |
| INDMOVIMENTACAO | NUMBER | Indicador de Movimentação (0 = Sem operação/ 1 = Com operação) | OPERACIONAL | — |
| SALDOCREDANTDIFAL | NUMBER(22,6) | Saldo credor anterior referente ao diferencial de aliquota | OPERACIONAL | — |
| VLTOTDEBITOSDIFAL | NUMBER(22,6) | Valor total dos debitos do Difal | OPERACIONAL | — |
| VLOUTDEBDIFAL | NUMBER(22,6) | Valor de outros debitos do Difal | OPERACIONAL | — |
| VLTOTDEBFCP | NUMBER(22,6) | Valor total do debitos por Saida de Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLTOTCREDDIFAL | NUMBER(22,6) | Valor total dos Creditos do Difal | OPERACIONAL | — |
| VLTOTCREDFCP | NUMBER(22,6) | Valor total dos creditos por entradas de Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLOUTCREDDIFAL | NUMBER(22,6) | Valor de outros creditos do Difal | OPERACIONAL | — |
| VLSLDDEVANTDIFAL | NUMBER(22,6) | Saldo devedor antes do Difal | OPERACIONAL | — |
| VLDEDDIFAL | NUMBER(22,6) | Valor a ser deduzido por apuração do Difal | OPERACIONAL | — |
| VLRECDIFAL | NUMBER(22,6) | Valor recolhido ou a recolher do Difal | OPERACIONAL | — |
| VLSLDCREDTRANSPORTAR | NUMBER(22,6) | Valor a transportar para o periodo posterior referente ao Difal | OPERACIONAL | — |
| DEBESPDIFAL | NUMBER(22,6) | Débitos especiais feitos extra apuração para o Difal | OPERACIONAL | — |
| SALDOCREDANTFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLTOTDEBITOSFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLOUTDEBFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLSLDDEVANTFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLDEDFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLRECFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLSLDCREDTRANSPORTARFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| DEBESPFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |
| VLOUTCREDFCP | NUMBER(22,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
