# 📊 Tabela: PCESTANALITICOVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIALESTOQUE | VARCHAR2(2) | O código da filial onde o estoque foi/será reservado. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | O número do pedido usado na reserva. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | A posição do pedido durante a reserva. | CHAVE PRIMÁRIA (PK) | — |
| NUMOS | NUMBER(10,0) | O número da Ordem de serviço usada na reserva. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSAVULSA | NUMBER(10,0) | O número da transação de Ordem de serviço avulsa usada na reserva. | CHAVE PRIMÁRIA (PK) | — |
| POSICAOPED | VARCHAR2(2) | A posição em que o estoque se encontra. Existe apenas duas posições para o estoque duratne a venda "R - Para reservado" e "P - Para pendente". | OPERACIONAL | — |
| POSICAOEST | VARCHAR2(2) | Data da reserva. | OPERACIONAL | — |
| DATA | DATE | Código do produto usado na reserva. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Quantidade reservada. | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Número de sequencia do item no pedido. | OPERACIONAL | — |
| ROTINAULTALT | VARCHAR2(80) | Rotina que fez a ultima alteração do registro. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(80) | Rotina que lançou o resgistro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
