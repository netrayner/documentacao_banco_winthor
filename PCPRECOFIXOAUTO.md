# 📊 Tabela: PCPRECOFIXOAUTO

> **Descrição (Oracle):** Tabela de componentes para auto peças

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DTINICIO | DATE | Data inicial | OPERACIONAL | — |
| DTFIM | DATE | Data final | OPERACIONAL | — |
| TIPOPOLITICA | VARCHAR2(1) | Tipo política | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODTIPOCLI | NUMBER(10,0) | Código do tipo de cliente | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| PRECOFIXO | NUMBER(18,6) | Preço Fixo | OPERACIONAL | — |
| PERCCOMISSAO | NUMBER(6,2) | Percentual de Comissão | OPERACIONAL | — |
| QTINICIOINTERVALO | NUMBER(10,0) | Quantidade intervalo inicial | OPERACIONAL | — |
| QTFIMINTERVALO | NUMBER(10,0) | Quantidade intervalo final | OPERACIONAL | — |
| QTOFERTA | NUMBER(10,0) | Quantidade da Oferta | OPERACIONAL | — |
| DTCANCEL | DATE | Data de Cancelamento | OPERACIONAL | — |
| QTMINIMA | NUMBER(10,0) | Quantidade mínima | OPERACIONAL | — |
| MULTIPLO | NUMBER(10,0) | Mutiplo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
