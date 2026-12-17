# 📊 Tabela: PCLOGFATVAREJO

> **Descrição (Oracle):** Tabela de LOGs do Servidor de Faturamento Varejo

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Numero do caixa | OPERACIONAL | — |
| TIPO | VARCHAR2(20) | Tipo de ocorrencia | OPERACIONAL | — |
| ARQUIVO | CLOB | Detalhes | OPERACIONAL | — |
| DETALHES | CLOB | Detalhes | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| NUMLOG | NUMBER(10,0) | Numero sequencial | CHAVE PRIMÁRIA (PK) | — |
| NUMPEDECF | NUMBER(10,0) | NUMERO DE PEDIDO ECF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
