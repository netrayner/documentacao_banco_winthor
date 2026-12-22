# 📊 Tabela: PCDADOSXMLDOCFISCAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CHAVENFE | VARCHAR2(45) | Chave de acesso da nota fiscal. | OPERACIONAL | — |
| TAGXML | VARCHAR2(200) | Caminho da tag do xml. | OPERACIONAL | — |
| VALOR | VARCHAR2(800) | Valor da tag do xml. | OPERACIONAL | — |
| ESTRUTURA | VARCHAR2(200) | Coluna de agrupamento por tag pai (emitente, destinatario, etc). | OPERACIONAL | — |
| CAMPOIDENT | VARCHAR2(40) | Campo de identificação do conjunto agrupado (numero da nota, código do produto, etc). | OPERACIONAL | — |
| VALORIDENT | VARCHAR2(200) | Valor do campo de identificação. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sequência do produto na nota. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
