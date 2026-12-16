# 📊 Tabela: PCGIRODIAFIGURA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código da figura | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(250) | Descrição da figura | OPERACIONAL | — |
| CODPERIODO | NUMBER(6,0) | Código do período | OPERACIONAL | — |
| PICO | NUMBER(18,6) | Percentaul de pico | OPERACIONAL | — |
| VALE | NUMBER(18,6) | Percentual de vale | OPERACIONAL | — |
| USATRANSFERENCIA | VARCHAR2(1) | Usa registro de transferência | OPERACIONAL | — |
| USAKIT | VARCHAR2(1) | Usa registro de kit / produção | OPERACIONAL | — |
| USAFALTA | VARCHAR2(1) | Usa registro de falta na venda | OPERACIONAL | — |
| TIPOESTOQUE | VARCHAR2(1) | Tipo do estoque | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| USATRANSFERENCIAFILIALRETIRA | VARCHAR2(1) | Usa transferência de filial retira para calculo do giro | OPERACIONAL | — |
| USATRANSFERENCIAFILIALVIRTUAL | VARCHAR2(1) | Usa transferência de filial virtual para calculo do giro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
