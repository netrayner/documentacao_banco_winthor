# 📊 Tabela: PCAUTDOWNLOADXMLNOVOSPROCESSOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| CODFORNECAUTORIZADO | NUMBER(6,0) | Cód. Fornecedor autorizado a fazer download do xml | OPERACIONAL | — |
| PROCESSO | VARCHAR2(1) | Diferencia o registro por provessos, hoje usado na 535, possuem valores 1 e 2 | OPERACIONAL | — |
| CODFORNECPRODVENDA | NUMBER(6,0) | Cód. Fornecedor do produto na venda | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial que esta realizando a autorização | OPERACIONAL | — |
| CNPJCPF | VARCHAR2(14) | CNPJ/CPF do autorizado a baixar XML | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
