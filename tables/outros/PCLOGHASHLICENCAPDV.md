# 📊 Tabela: PCLOGHASHLICENCAPDV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MAQUINA | VARCHAR2(64) | Máquina que está alterando | OPERACIONAL | — |
| DATA | DATE | Data da gravação | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Aplicação que está alterando | OPERACIONAL | — |
| OSUSER | VARCHAR2(64) | Usuário do SO | OPERACIONAL | — |
| QTLICENCA | NUMBER(3,0) | Quantidade de licenças | OPERACIONAL | — |
| QTLICENCAEMUSO | NUMBER(3,0) | Quantidade de licenças em uso no momento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
