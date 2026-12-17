# 📊 Tabela: PCBONUSILOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(10,0) | Numero do bônus | OPERACIONAL | — |
| NUMBONUS_ANTES | NUMBER(10,0) | Numbonus_antes | OPERACIONAL | — |
| ACAO | VARCHAR2(20) | Ação do comando | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Cod. produto | OPERACIONAL | — |
| CODPROD_ANTES | NUMBER(6,0) | Codprod_antes | OPERACIONAL | — |
| QTNF | NUMBER(20,6) | Qt. nota fiscal | OPERACIONAL | — |
| QTNF_ANTES | NUMBER(20,6) | QTNF_ANTES | OPERACIONAL | — |
| QTENTRADA | NUMBER(20,6) | Qt. entrada | OPERACIONAL | — |
| QTENTRADA_ANTES | NUMBER(20,6) | QTENTRADA_ANTES | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Qt. avaria | OPERACIONAL | — |
| QTAVARIA_ANTES | NUMBER(20,6) | Qtavaria_antes | OPERACIONAL | — |
| QTFALTA | NUMBER(20,6) | Qt. de falta | OPERACIONAL | — |
| QTFALTA_ANTES | NUMBER(20,6) | Qtfalta_antes | OPERACIONAL | — |
| QTEXCESSO | NUMBER(20,6) | Qt.excesso | OPERACIONAL | — |
| QTEXCESSO_ANTES | NUMBER(20,6) | Qtexcesso_antes | OPERACIONAL | — |
| ENDERECADO | VARCHAR2(1) | Enderecado | OPERACIONAL | — |
| ENDERECADO_ANTES | VARCHAR2(1) | Enderecado_antes | OPERACIONAL | — |
| DTVALIDADE | DATE | Dtvalidade | OPERACIONAL | — |
| DTVALIDADE_ANTES | DATE | Dtvalidade_antes | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Numero do lote | OPERACIONAL | — |
| NUMLOTE_ANTES | VARCHAR2(15) | Numlote_antes | OPERACIONAL | — |
| VMACHINE | VARCHAR2(80) | Maquina do usuário | OPERACIONAL | — |
| VPROGRAM | VARCHAR2(48) | Programa responsável | OPERACIONAL | — |
| VTERMINAL | VARCHAR2(30) | Terminal do usuário | OPERACIONAL | — |
| VOSUSER | VARCHAR2(30) | Usuário responsavel | OPERACIONAL | — |
| DATA | DATE | Data do LOG | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
