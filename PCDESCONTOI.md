# 📊 Tabela: PCDESCONTOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Indica o código da campanha de desconto. | CHAVE PRIMÁRIA (PK) | — |
| SEQUENCIA | NUMBER(10,0) | Indica o código do item de campanha de desconto. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto do item da campanha de descontos. | OPERACIONAL | — |
| QTMINIMA | NUMBER(12,6) | Indica a quantidade mínima para efetivar desconto. | OPERACIONAL | — |
| PERDESC | NUMBER(12,6) | Indica o percentual de desconto concedido ao atingir quantidade. | OPERACIONAL | — |
| TIPOPRODUTO | VARCHAR2(1) | Indica o tipo do produto da campanha. | OPERACIONAL | — |
| QTMAXIMA | NUMBER(12,6) | Quantidade máxima para intervalo da politica de desconto. | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(2) | Define qual o tipo de desconto será aplicado para o produto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código da Embalagem do produto | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
