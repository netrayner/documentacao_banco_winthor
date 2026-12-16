# 📊 Tabela: PCREINFR2060C

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador do cabeçalho | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Grupo de empresas | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês em que o registro foi efetuado | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano em que o registro foi efetuado | OPERACIONAL | — |
| TIPOINSCRICAO | VARCHAR2(1) | Tipo de inscricao ultilizada no registro | OPERACIONAL | — |
| RECIBO | VARCHAR2(150) | Recibo de retorno da receita federal | OPERACIONAL | — |
| DTALTERACAO | DATE | Data em que foi realizada a última alteração | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial ao qual o registro está associado | OPERACIONAL | — |
| ID_XML | VARCHAR2(100) | Id do XML de envio | OPERACIONAL | — |
| RECUPERACAO_RECIBO | VARCHAR2(10) | Informaç.ão se o recibo foi obtido por consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
