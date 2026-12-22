# 📊 Tabela: PCRESTRICAOTIPOENTFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial para restrição do tipo de entrega | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Restrição de tipo de entrega por filial | OPERACIONAL | — |
| PERMITIR | VARCHAR2(1) | Permitir ou não o tipo de entrega na filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Informar se é Venda assistida | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
