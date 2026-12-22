# 📊 Tabela: PCMENSAGENSBOLEPIX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Chave primária | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(50) | Descrição da mensagem | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(50) | Mensagem bolepix | OPERACIONAL | — |
| VARIAVEL_VINCULADA | NUMBER(10,0) | Campo código da tabela PCVARIAVEISBOLEPIX | CHAVE ESTRANGEIRA (FK) | [PCVARIAVEISBOLEPIX](PCVARIAVEISBOLEPIX.md) |
| STATUS | VARCHAR2(1) | Status da mensagem, sendo A para ativa e I para inativa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
