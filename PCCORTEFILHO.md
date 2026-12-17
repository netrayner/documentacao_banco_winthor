# 📊 Tabela: PCCORTEFILHO

> **Descrição (Oracle):** Tabela de log da emissão do mapa das notas de simples remessa

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Cód. Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Num. Sequencia | CHAVE PRIMÁRIA (PK) | — |
| QTSEPARADA | NUMBER(8,2) | Qtde. separada | OPERACIONAL | — |
| QTCORTADA | NUMBER(8,2) | Qtde. cortada | OPERACIONAL | — |
| DATA_CORTE | DATE | Data do corte | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Num. Carregamento | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC | NUMBER(8,0) | Cod. Funcinario de lançamento | OPERACIONAL | — |
| NUMPED | NUMBER(8,0) | Numero do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCONF | NUMBER(8,0) | Cód. Do conferente | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Cod. Do separador | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód. Filial | OPERACIONAL | — |
| QTORIG | NUMBER(20,6) | Qtde. original | OPERACIONAL | — |
| QTFALTA | NUMBER(8,2) | Qtd. Faltante | OPERACIONAL | — |
| MOTIVO | VARCHAR2(80) | Motivo do corte | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Cód cliente | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Cód. Rca | OPERACIONAL | — |
| DTFINALCHECKOUT | DATE | Data. De finalizacao da conf. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Rotina geradora do registros | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Hora do corte | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Minuto do corte | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Tipo de venda | OPERACIONAL | — |
| CODEMITENTEPED | NUMBER(8,0) | Emitente do pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
