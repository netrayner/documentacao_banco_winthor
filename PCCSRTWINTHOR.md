# 📊 Tabela: PCCSRTWINTHOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(6,0) | Código sequencial da tabela | CHAVE PRIMÁRIA (PK) | — |
| UF | VARCHAR2(2) | Unidade da federação onde o código foi registrado | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente de emissão do documento eletrônico | OPERACIONAL | — |
| CNPJ | VARCHAR2(14) | CNPJ do Totvs Winthor | OPERACIONAL | — |
| IDCSRT | VARCHAR2(2) | Identificador do código CSRT da Totvs junto à UF | OPERACIONAL | — |
| CSRT | VARCHAR2(64) | Código CSRT da Totvs junto à UF | OPERACIONAL | — |
| DATAINICIO | DATE | Data de início da norma técnica | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
