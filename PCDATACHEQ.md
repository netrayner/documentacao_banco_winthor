# 📊 Tabela: PCDATACHEQ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CGCENT | VARCHAR2(18) | Campo utilizado para informar o CPF/CNPJ do cliente. | CHAVE PRIMÁRIA (PK) | — |
| NUMBANCO | NUMBER(4,0) | Indica o número do banco. | CHAVE PRIMÁRIA (PK) | — |
| NUMAGENCIA | NUMBER(4,0) | Indica o número da agência. | CHAVE PRIMÁRIA (PK) | — |
| QTOCORRENCIA | NUMBER(3,0) | Indica a quantidade de ocorrências. | OPERACIONAL | — |
| DTULTOCORRENCIA | DATE | Indica a data da última ocorrência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
