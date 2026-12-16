# 📊 Tabela: PCCONTROLEOBJETOSBD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOMEOBJETO | VARCHAR2(100) | Nome do objeto no banco de dados | OPERACIONAL | — |
| EM_UTILIZACAO | VARCHAR2(1) | Flag que diz se o objeto esta em uso ou não (S, N) | OPERACIONAL | — |
| DATA | DATE | Data de registro do controle | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(60) | Programa que esta ou estava utilizando o objeto | OPERACIONAL | — |
| MAQUINA | VARCHAR2(60) | Maquina onde o programa estava sendo executado | OPERACIONAL | — |
| TERMINAL | VARCHAR2(60) | Terminal onde o programa estava sendo executado | OPERACIONAL | — |
| OSUSER | VARCHAR2(60) | Usuario da rede que estava utilizando o programa | OPERACIONAL | — |
| USUARIOWINTHOR | VARCHAR2(60) | Usuario do Winthor que estava utilizando o programa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
