# 📊 Tabela: PCGUIASELO

> **Descrição (Oracle):** Armazenar informações dos cadastros das guias de selo

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGUIA | NUMBER(10,0) | Código interno necessário para determinar qual guia o sistema movimenta primeiro. | CHAVE PRIMÁRIA (PK) | — |
| DTINCLUSAO | DATE | Data de inclusão da guia no sistema | OPERACIONAL | — |
| CODUSUR | NUMBER(6,0) | Usuário que fez a alteração da guia no sistema | OPERACIONAL | — |
| NUMGUIA | VARCHAR2(14) | Número da Guia | OPERACIONAL | — |
| DTGUIA | DATE | Data de emissão da Guia | OPERACIONAL | — |
| QTSELOSGUIA | NUMBER(14,0) | Quantidade de selos presentes na guia | OPERACIONAL | — |
| NUMSELOINICIAL | VARCHAR2(20) | Número do selo inicial da guia | OPERACIONAL | — |
| NUMSELOFINAL | VARCHAR2(20) | Número do selo final da guia | OPERACIONAL | — |
| GRUPOSELO | VARCHAR2(20) | Grupo ou Subgrupo dos selos da guia, se houver. | OPERACIONAL | — |
| SERIESELO | VARCHAR2(3) | Série dos selos da guia | OPERACIONAL | — |
| CODCOR | NUMBER(6,0) | Codigo da cor dos selos da guia | OPERACIONAL | — |
| OBSCANCEL | VARCHAR2(100) | Observação em caso de cancelamento do registro da guia | OPERACIONAL | — |
| CODUSURCANCEL | NUMBER(6,0) | Código do usuário que cancelou o registro da guia | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento do registro da guia | OPERACIONAL | — |
| CODGRUPO | NUMBER(6,0) | Código do grupo de produtos, criado para controlar as saídas dos produtos que utilizam selo. Se houver venda do produto que está no grupo, o sistema considera a venda no livro de controle para a guia cadastrada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
