# 📊 Tabela: PCWMSIMPRESSAOAUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Filial da configuração | OPERACIONAL | — |
| CODCONF | NUMBER(8,0) | Código da configuração | CHAVE PRIMÁRIA (PK) | — |
| TIPOOS | NUMBER(4,0) | Tipo da O.S | OPERACIONAL | — |
| TIPODOC | CHAR(1) | Tipo do Documento | OPERACIONAL | — |
| NOME_IMPRESSORA | VARCHAR2(60) | Nome da Impressora | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
