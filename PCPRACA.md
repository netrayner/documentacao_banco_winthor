# 📊 Tabela: PCPRACA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRACA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PRACA | VARCHAR2(25) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| ROTA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| SEQROTA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| POPULACAO | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| PERFRETEPROGRESS | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODPRACAORIG | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DISTANCIA | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLPAUTAFRETE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODPRACAORIG2 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODPRACAORIG3 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODPRACAORIG4 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODMUNIC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTCADASTRO | DATE | Data em que foi efetuado o cadastro da praça. | OPERACIONAL | — |
| CEPINICIAL | VARCHAR2(9) | Código do CEP Inicial da Praça. | OPERACIONAL | — |
| CEPFINAL | VARCHAR2(9) | Código do CEP Final da Praça. | OPERACIONAL | — |
| PRIORIDADEENTREGA | VARCHAR2(1) | Prioridade de entrega de pedidos na praça. | OPERACIONAL | — |
| TIPOPRACA | VARCHAR2(1) | Tipo de Praça F ou P - Frete ou Praça. | OPERACIONAL | — |
| OBS | VARCHAR2(300) | Indica as obsevações para o cadastro de praça. | OPERACIONAL | — |
| CODPRACAPRINCIPAL | NUMBER(4,0) | Indica o código da praça principal. | OPERACIONAL | — |
| VLMINCARREG | NUMBER(12,2) | Vl. Mínimo Montagem Carga. | OPERACIONAL | — |
| PERCMINCARREG | NUMBER(10,2) | Variação do valor minimo de carga | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
