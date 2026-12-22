# 📊 Tabela: PCLOGECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de inclusão do registro | OPERACIONAL | — |
| ACAO | VARCHAR2(50) | Ações do log | OPERACIONAL | — |
| TIPOINTEGRACAO | VARCHAR2(50) | Tipo de integração | OPERACIONAL | — |
| TIPOLOG | VARCHAR2(50) | Tipo de log | OPERACIONAL | — |
| CODIGOWITHOR | NUMBER(10,0) | Código do winthor | OPERACIONAL | — |
| CODIGOECOMMERCE | NUMBER(10,0) | Código do ecommerce | OPERACIONAL | — |
| FILIALID | NUMBER(10,0) | Identificador da filial ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |
| DETALHE | CLOB | Detalhes do log | OPERACIONAL | — |
| MENSSAGEM | CLOB | Mensagem do log | OPERACIONAL | — |
| FILIALWINTHOR | NUMBER(10,0) | Identificador da filial winthor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
