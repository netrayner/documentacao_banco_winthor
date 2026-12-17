# 📊 Tabela: PCCONDVENDALINHA

> **Descrição (Oracle):** Condições de vendas por linha de prazo

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONDICAOVENDA | NUMBER(6,0) | Código da condição de venda | CHAVE PRIMÁRIA (PK) | — |
| CODLINHAPRAZO | NUMBER(6,0) | Código da linha de prazo | CHAVE PRIMÁRIA (PK) | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |
| PERCDESCBONIFNOTA | NUMBER(12,4) | Percentual de desconto de bonificação da NF | OPERACIONAL | — |
| PERCDESCOMNOTA | NUMBER(12,4) | Percentual de desconto comercial da NF | OPERACIONAL | — |
| PERCDESCBOLETO | NUMBER(12,4) | Percentual de desconto do Boleto | OPERACIONAL | — |
| TIPOINCIDENCIADESCOM | VARCHAR2(1) | Tipo de incidência da política de desconto | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(12,4) | Percentual de desconto financeiro por linha de prazo | OPERACIONAL | — |
| TIPOVALIDADESCINDUSTRIA | VARCHAR2(1) | Tipo de Validação do Desconto da Indústria | OPERACIONAL | — |
| DESCMAXINDUSTRIA | NUMBER(12,4) | Desconto Máximo da Indústria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
