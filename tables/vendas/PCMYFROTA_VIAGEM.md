# 📊 Tabela: PCMYFROTA_VIAGEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDINTEGRACAOMYFROTA | RAW(16) | Número da integração com myfrota | OPERACIONAL | — |
| NOME | VARCHAR2(200) | Descrição da integração com myfrota | OPERACIONAL | — |
| ATUALIZADO | CHAR(1) | Status da atualização P=Pendente S=Atualizado | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
