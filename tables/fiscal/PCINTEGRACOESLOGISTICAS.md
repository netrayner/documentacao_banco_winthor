# 📊 Tabela: PCINTEGRACOESLOGISTICAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TABELA | VARCHAR2(50) | Nome da tabela no Winthor | OPERACIONAL | — |
| ID | NUMBER(10,0) | Identificador da tabela | CHAVE PRIMÁRIA (PK) | — |
| CAMPO | VARCHAR2(50) | Campo chave primária da tabela especificada | OPERACIONAL | — |
| IDINTERNO | VARCHAR2(100) | ID Interno do Winhor para comparação e que equivale ao ID Externo | OPERACIONAL | — |
| IDEXTERNO | VARCHAR2(100) | ID Externo para comparação e que equivale ao ID Interno do Winhor | OPERACIONAL | — |
| IDVIAGEM | NUMBER(10,0) | Identificador da viagem do sistema externo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
