# 📊 Tabela: PCMENSAGEMROTINA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Indica o código mensagem. | CHAVE PRIMÁRIA (PK) | — |
| TITULO | VARCHAR2(60) | Indica o titulo mensagem. | OPERACIONAL | — |
| DESCRICAOCURTA | VARCHAR2(100) | Indica a descrição mensagem. | OPERACIONAL | — |
| DESCRICAOCOMPLETA | VARCHAR2(200) | Indica o conteúdo mensagem. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Indica o código rotina. | CHAVE PRIMÁRIA (PK) | — |
| ORIENTACOES | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
