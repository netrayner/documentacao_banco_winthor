# 📊 Tabela: PCPENDENCIAECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(250) | Descrição da pendência | OPERACIONAL | — |
| DTHORAREGISTRO | DATE | Data e hora da inclusão do registro | OPERACIONAL | — |
| TIPOINTEGRACAO | VARCHAR2(50) | Tipo de integração | OPERACIONAL | — |
| EXCLUIDO | NUMBER(1,0) | Inform a se o registro está excluído | OPERACIONAL | — |
| FILIALID | NUMBER(10,0) | Código da filial ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| CATALOGOPENDECIACODIGO | NUMBER(10,0) | Código do catálogo de pendências | CHAVE ESTRANGEIRA (FK) | [PCCATALOGOPENDENCIA](../outros/PCCATALOGOPENDENCIA.md) |
| CODIGOERP | NUMBER(10,0) | Código do ERP | OPERACIONAL | — |
| CODIGOPEDWEB | NUMBER(10,0) | Código do pedido web | OPERACIONAL | — |
| FILIALWINTHOR | VARCHAR2(2) | Código da filial winthor | OPERACIONAL | — |
| CGCCLIENTE | VARCHAR2(32) | Cnpj do cliente que comprou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
