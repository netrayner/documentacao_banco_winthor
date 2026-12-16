# 📊 Tabela: PCPECASCONFERIDAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código produto | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Número da O.S. | OPERACIONAL | — |
| PESO | NUMBER(20,8) | Peso da peça | OPERACIONAL | — |
| USUARIO | NUMBER(8,0) | Usuário de inclusão | OPERACIONAL | — |
| DATA | DATE | Data incrementação | OPERACIONAL | — |
| ROTINA | VARCHAR2(10) | Rotina | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número lote caso exista | OPERACIONAL | — |
| ORDEMLANC | NUMBER(8,0) | Ordem de lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
