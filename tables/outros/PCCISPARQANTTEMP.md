# 📊 Tabela: PCCISPARQANTTEMP

> **Descrição (Oracle):** Tabela temporaria de log de dados gerados para a CISP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CNPJCISP | VARCHAR2(20) | CNPJ ou CPF do cliente | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data que foi gerado o ultimo arquivo | OPERACIONAL | — |
| DTULTIMACOMPRA | DATE | Data da Ultima Compra do Cliente | OPERACIONAL | — |
| VALORULTIMACOMPRA | NUMBER(12,2) | Valor da Ultima Compra | OPERACIONAL | — |
| VALORDEBITOATUAL | NUMBER(12,2) | Valor do Débito atual do cliente na empresa | OPERACIONAL | — |
| VLDEBITOAVENCER | NUMBER(12,2) | Valor do Débito atual de titulos não vencidos | OPERACIONAL | — |
| MEDIAPONDERADAAVENCER | NUMBER(12,2) | Média Ponderada dos titulos a vencer | OPERACIONAL | — |
| PRAZOMEDIOVENDAS | NUMBER(12,2) | Prazo médio das vendas | OPERACIONAL | — |
| VLDEBITOVENCMAIS5DIAS | NUMBER(12,2) | Valor dos Débitos Venc a mais de 5 dias | OPERACIONAL | — |
| MEDIAPONDERADAVENCMAIS5DIAS | NUMBER(12,2) | Média Ponderada dos titulos vencidos a mais de 5 dias | OPERACIONAL | — |
| VLDEBITOVENCMAIS15DIAS | NUMBER(12,2) | Valor dos Débitos Venc a mais de 15 dias | OPERACIONAL | — |
| MEDIAPONDERADAVENCMAIS15DIAS | NUMBER(12,2) | Média Ponderada dos titulos vencidos a mais de 15 dias | OPERACIONAL | — |
| VLDEBITOVENCMAIS30DIAS | NUMBER(12,2) | Valor dos Débitos Venc a mais de 30 dias | OPERACIONAL | — |
| VLPAGOMESPASSADO | NUMBER(12,2) | Valor Pago pelo cliente no Mês Passado | OPERACIONAL | — |
| DTMAIORACUMULADO | DATE | Data que o cliente teve maior saldo Devedor | OPERACIONAL | — |
| VALORMAIORACUMULADO | NUMBER(12,2) | Maior Valor que o Cliente teve de saldo Devedor | OPERACIONAL | — |
| MEDIAPONDERADAATRASOPAGO | NUMBER(12,2) | Média ponderada de pagamentos atrasados | OPERACIONAL | — |
| MEDIAARITMETPAGO | NUMBER(12,2) | Média Aritmética de Pagamentos | OPERACIONAL | — |
| MEDIAPONDERADAVENCMAIS30DIAS | NUMBER(12,2) | Média Ponderada dos titulos vencidos a mais de 30 dias | OPERACIONAL | — |
| DTPENCOMPRA | DATE | Data da penultima compra | OPERACIONAL | — |
| VLRPENCOMPRA | NUMBER(12,2) | Valor da penultima compra | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
