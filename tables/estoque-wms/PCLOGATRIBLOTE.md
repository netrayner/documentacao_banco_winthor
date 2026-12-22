# 📊 Tabela: PCLOGATRIBLOTE

> **Descrição (Oracle):** Atribuíção de Lote na saída do carregamento

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do Pedido | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Máquina | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário | OPERACIONAL | — |
| DATA | DATE | Data | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
