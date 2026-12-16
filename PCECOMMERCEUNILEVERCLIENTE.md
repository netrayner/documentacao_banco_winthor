# 📊 Tabela: PCECOMMERCEUNILEVERCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial que recebeu o cliente | CHAVE PRIMÁRIA (PK) | [PCFILIAL](PCFILIAL.md) |
| CODCLI | NUMBER(6,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | [PCCLIENT](PCCLIENT.md) |
| DTINCLUSAO | DATE | Data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
