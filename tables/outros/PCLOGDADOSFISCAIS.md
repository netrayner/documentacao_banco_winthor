# 📊 Tabela: PCLOGDADOSFISCAIS

> **Descrição (Oracle):** Tabela de LOG para Dados Fiscais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFUNC | NUMBER(8,0) | Código do funcionário no Winthor | OPERACIONAL | — |
| TIPOOBJ | VARCHAR2(1) | Tipo da tabela de origem | OPERACIONAL | — |
| CODOBJ | NUMBER(6,0) | Código do fornecedor ou cliente ou produto | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Nome da rotina que alterou | OPERACIONAL | — |
| OBS | VARCHAR2(40) | Observação sobre a alteração | OPERACIONAL | — |
| CAMPO | VARCHAR2(30) | Nome do campo que foi alterado | OPERACIONAL | — |
| VALORANT | CLOB | Valor anterior do campo | OPERACIONAL | — |
| VALORATU | CLOB | Valor atual do campo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
