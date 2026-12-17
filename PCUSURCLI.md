# 📊 Tabela: PCUSURCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(4,0) | Código do RCA ¿ Ajuda para o campo | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do Cliente ¿ Ajuda para o campo | CHAVE PRIMÁRIA (PK) | — |
| TIPOOPER | VARCHAR2(1) | Tipo Oper. ¿ Ajuda para o campo | OPERACIONAL | — |
| CODUSURPADRAO | NUMBER(6,0) | Indica o Código do RCA padrão(iniciar venda) | OPERACIONAL | — |
| ENVIAFV | VARCHAR2(1) | Limitar envio de informações par FV | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
