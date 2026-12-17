# 📊 Tabela: PCEQUIFAX

> **Descrição (Oracle):** Responsável em armazenar informações de consultas realizadas por tipo de produtos da equifax

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(5,0) | Identificador do Registro | CHAVE PRIMÁRIA (PK) | — |
| IDTIPOPRODUTO | NUMBER(2,0) | Código do produto da Equifax | OPERACIONAL | — |
| NOMETIPOPRODUTO | VARCHAR2(30) | Descrição do Produto da Equifax | OPERACIONAL | — |
| DATAHORA | DATE | Data/Hora Execução da Consulta | OPERACIONAL | — |
| CODFUNC | VARCHAR2(10) | Funcionário que executou a pesquisa | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente Utilizado na Consulta | OPERACIONAL | — |
| CNPJ | VARCHAR2(20) | CPF/CNPJ do cliente | OPERACIONAL | — |
| XML | CLOB | XML de retorno da consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
