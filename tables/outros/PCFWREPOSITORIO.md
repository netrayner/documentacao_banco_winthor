# 📊 Tabela: PCFWREPOSITORIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SERVICO | VARCHAR2(200) | Descrição | CHAVE PRIMÁRIA (PK) | — |
| VERSAO | VARCHAR2(10) | Versão | CHAVE PRIMÁRIA (PK) | — |
| PATCH | NUMBER(4,0) | Patch | OPERACIONAL | — |
| CRIPTOGRAFADO | VARCHAR2(1) | Criptografado | OPERACIONAL | — |
| SCRIPT | CLOB | Script | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(32) | Assinautra do serviço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
