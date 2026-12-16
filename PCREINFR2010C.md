# 📊 Tabela: PCREINFR2010C

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Identificador do grupo | OPERACIONAL | — |
| MES | NUMBER(8,0) | Mês de referência | OPERACIONAL | — |
| ANO | NUMBER(8,0) | Ano de referência | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do fornecedor | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| RECIBO | VARCHAR2(150) | Numero de identificação do recibo | OPERACIONAL | — |
| CODCONSTCIVIL | NUMBER(2,0) | Código de construção civil | OPERACIONAL | — |
| DTALTERACAO | DATE | Data da alteração | OPERACIONAL | — |
| ID_XML | VARCHAR2(100) | Id do XML de envio | OPERACIONAL | — |
| RECUPERACAO_RECIBO | VARCHAR2(10) | Informaç.ão se o recibo foi obtido por consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
