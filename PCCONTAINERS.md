# 📊 Tabela: PCCONTAINERS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDCONTROLEEMBARQUE | VARCHAR2(20) | Identificação do controle de embarque. | CHAVE PRIMÁRIA (PK) | — |
| IDCONTAINER | VARCHAR2(20) | Identificação do container | CHAVE PRIMÁRIA (PK) | — |
| DTPREVDEVOLUCAO | DATE | Data de previsão para devolução | OPERACIONAL | — |
| DTDEVOLUCAO | DATE | Data devolução | OPERACIONAL | — |
| LACRES | VARCHAR2(300) | Descrição dos números que identificam os lacres dos containers | OPERACIONAL | — |
| TIPOCONTAINER | VARCHAR2(200) | Descrição para definir o tipo do container. | OPERACIONAL | — |
| DTCHEGADA | DATE | Data de chegada do container. | OPERACIONAL | — |
| DIASCARENCIA | NUMBER(6,0) | Dias de carência | OPERACIONAL | — |
| VLDIARIA | NUMBER(12,4) | Valor da diária | OPERACIONAL | — |
| VLCOTACAO | NUMBER(12,4) | Valor unitário da moeda | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro do containers | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
