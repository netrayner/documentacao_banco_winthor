# 📊 Tabela: PCRAZAOPERIODOFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MES | NUMBER(2,0) | Indica o mês gerador do razão auxiliar. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Indica o ano gerador do razão auxiliar. | CHAVE PRIMÁRIA (PK) | — |
| ENCERRADO | VARCHAR2(1) | Indica encerredo com exito | OPERACIONAL | — |
| PERIODO | VARCHAR2(40) | Indica a descrição do período. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
