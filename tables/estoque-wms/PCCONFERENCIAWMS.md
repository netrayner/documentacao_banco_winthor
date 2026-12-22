# 📊 Tabela: PCCONFERENCIAWMS

> **Descrição (Oracle):** Tabela que registra a conferência dos produtos no WMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(10,0) | Indica o número de sequencia | CHAVE PRIMÁRIA (PK) | — |
| NUMOS | NUMBER(10,0) | Indicaa ordem de serviço | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Indica a transação WMS | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do Produto | OPERACIONAL | — |
| QT | NUMBER(20,8) | Indica a quantidade | OPERACIONAL | — |
| QTCONFERIDA | NUMBER(20,8) | Indica a quantidade conferida | OPERACIONAL | — |
| TIPOCONFERENCIA | VARCHAR2(2) | Indica o tipo de conferencia | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data Inicio | OPERACIONAL | — |
| DTFIM | DATE | Indica a data final | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Indica o codigo do funcionário | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Indica o numero do carregamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o numero do pedido | OPERACIONAL | — |
| SEMAFORO | NUMBER(1,0) | Indica a identificação de integração | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Indica o código da rotina. | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Código da distribuição do carregamento conferido. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | — |
| NUMVOL | NUMBER(6,0) | Número da volume | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
