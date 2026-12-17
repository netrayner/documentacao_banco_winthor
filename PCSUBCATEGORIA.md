# 📊 Tabela: PCSUBCATEGORIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSEC | NUMBER(6,0) | Código da Seção | CHAVE PRIMÁRIA (PK) | — |
| CODCATEGORIA | NUMBER(6,0) | Código da Categoria | CHAVE PRIMÁRIA (PK) | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Código da Sub-Categoria | CHAVE PRIMÁRIA (PK) | — |
| SUBCATEGORIA | VARCHAR2(40) | Descrição da Sub-Categoria | OPERACIONAL | — |
| IDINTEGRACAOCIASHOP | VARCHAR2(250) | Referência da sub-categoria no E-commerce CiaShop | OPERACIONAL | — |
| ENVIAECOMMERCE | VARCHAR2(1) | Identifica se o produto será enviado ao e-commerce | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração feita na subcategoria. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do cadastro da subcategoria | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | DATA ALTERACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
