# 📊 Tabela: PCPERIODOIMPORTACAOPEDIDOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| DOMINGO | VARCHAR2(1) | Flag que verifica se domingo pode receber importação de pedidos | OPERACIONAL | — |
| DOMINGOHORAINICIAL | DATE | Hora inicial que domingo pode receber importação | OPERACIONAL | — |
| DOMINGOHORAFINAL | DATE | Hora final que domingo pode receber importação | OPERACIONAL | — |
| SEGUNDA | VARCHAR2(1) | Flag que verifica se segunda pode receber importação de pedidos | OPERACIONAL | — |
| SEGUNDAHORAINICIAL | DATE | Hora inicial que segunda pode receber importação | OPERACIONAL | — |
| SEGUNDAHORAFINAL | DATE | Hora final que segunda pode receber importação | OPERACIONAL | — |
| TERCA | VARCHAR2(1) | Flag que verifica se terça pode receber importação de pedidos | OPERACIONAL | — |
| TERCAHORAINICIAL | DATE | Hora inicial que terça pode receber importação | OPERACIONAL | — |
| TERCAHORAFINAL | DATE | Hora final que terça pode receber importação | OPERACIONAL | — |
| QUARTA | VARCHAR2(1) | Flag que verifica se quarta pode receber importação de pedidos | OPERACIONAL | — |
| QUARTAHORAINICIAL | DATE | Hora inicial que quarta pode receber importação | OPERACIONAL | — |
| QUARTAHORAFINAL | DATE | Hora final que quarta pode receber importação | OPERACIONAL | — |
| QUINTA | VARCHAR2(1) | Flag que verifica se quinta pode receber importação de pedidos | OPERACIONAL | — |
| QUINTAHORAINICIAL | DATE | Hora inicial que quinta pode receber importação | OPERACIONAL | — |
| QUINTAHORAFINAL | DATE | Hora final que quinta pode receber importação | OPERACIONAL | — |
| SEXTA | VARCHAR2(1) | Flag que verifica se sexta pode receber importação de pedidos | OPERACIONAL | — |
| SEXTAHORAINICIAL | DATE | Hora inicial que sexta pode receber importação | OPERACIONAL | — |
| SEXTAHORAFINAL | DATE | Hora final que sexta pode receber importação | OPERACIONAL | — |
| SABADO | VARCHAR2(1) | Flag que verifica se sabado pode receber importação de pedidos | OPERACIONAL | — |
| SABADOHORAINICIAL | DATE | Hora inicial que sabado pode receber importação | OPERACIONAL | — |
| SABADOHORAFINAL | DATE | Hora final que sábado pode receber importação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
