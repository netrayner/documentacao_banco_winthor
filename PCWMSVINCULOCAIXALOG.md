# 📊 Tabela: PCWMSVINCULOCAIXALOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| USUARIO_CONF | NUMBER(6,0) | Usuario que fez a conferencia | OPERACIONAL | — |
| USUARIO_AUT | NUMBER(6,0) | Usuario que autorizou a troca | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Numero do carregamento | OPERACIONAL | — |
| DATA | DATE | Data da operacao | OPERACIONAL | — |
| CODCAIXA_ANT | NUMBER(8,0) | Codigo da caixa anterior | OPERACIONAL | — |
| CODCAIXA_ATUAL | NUMBER(8,0) | Novo codigo da caixa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
