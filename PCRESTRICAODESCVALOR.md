# 📊 Tabela: PCRESTRICAODESCVALOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRESTRICAODESC | NUMBER(10,0) | Código da restrição de desconto por valor de pedido. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial (opcional). | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da Região (opcional). | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto. | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código do funcionário que criou a restrição de desconto por valor de pedido. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de criação da restrição: gravar data e hora. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do último funcionário que alterou a restrição de desconto por valor de pedido. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração na restrição de desconto por valor de pedido. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
