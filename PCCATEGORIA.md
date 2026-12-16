# 📊 Tabela: PCCATEGORIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSEC | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCATEGORIA | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CATEGORIA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| IDINTEGRACAOCIASHOP | VARCHAR2(250) | Referência da categoria no E-commerce CiaShop | OPERACIONAL | — |
| ENVIAECOMMERCE | VARCHAR2(1) | Identifica se o produto será enviado ao e-commerce | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteracao | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
