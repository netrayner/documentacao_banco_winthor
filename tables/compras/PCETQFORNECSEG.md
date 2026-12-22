# 📊 Tabela: PCETQFORNECSEG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| VARIAVEL | VARCHAR2(1) | Possui tamanho variável | OPERACIONAL | — |
| AI | VARCHAR2(40) | Identificador de aplicação Gs1 128 | CHAVE PRIMÁRIA (PK) | — |
| INICIO | NUMBER | Início do segmento | OPERACIONAL | — |
| FIM | NUMBER | Fim do segmento | OPERACIONAL | — |
| DECIMAIS | NUMBER | Quantidade casas decimais | OPERACIONAL | — |
| IDETQFORNEC | NUMBER | Identificador etiqueta | CHAVE PRIMÁRIA (PK) | [PCETQFORNEC](PCETQFORNEC.md) |

---
*Documentação gerada automaticamente.*
