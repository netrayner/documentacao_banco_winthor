# 📊 Tabela: PCBRINDEEXRESTRICOES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBREX | NUMBER(6,0) | Código da campanha. | OPERACIONAL | — |
| VALIDACAO | VARCHAR2(2) | Tipo de validação para a restrição, "P"roibido ou "E"xclusivo. | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Tipo do objeto a ser validado para a restrição, "R"egião, "P"raça, Redes de Clientes "RC", "C"lientes, Cliente Principal "CP", "CL"asse de Venda dos clientes. | OPERACIONAL | — |
| CODIGO | NUMBER(6,0) | Código do objeto a ser validado, quando numérico. | OPERACIONAL | — |
| CODIGOA | VARCHAR2(6) | Código do objeto a ser validado, quando Alfanumérico. | OPERACIONAL | — |
| GRUPOREGRA | NUMBER(6,0) | Código da regra. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
