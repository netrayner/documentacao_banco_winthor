# 📊 Tabela: PCONBOARDPAGE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDPAGE | NUMBER(6,0) | Código da Página | CHAVE PRIMÁRIA (PK) | — |
| IDONBOARD | NUMBER(6,0) | Código do Onboard FK | OPERACIONAL | — |
| SEQUENCIA | NUMBER(3,0) | Sequencia de Exibição da Página | OPERACIONAL | — |
| TIPOCONTEUDO | VARCHAR2(10) | Tipo de Conteúdo da Página | OPERACIONAL | — |
| TITULO | VARCHAR2(50) | Título da Página | OPERACIONAL | — |
| EXPLICACAO | VARCHAR2(200) | Explicação da Página | OPERACIONAL | — |
| ICOBASE64 | CLOB | Ícone da Página | OPERACIONAL | — |
| SOMENTEADMIN | VARCHAR2(1) | Permissão de Visualização da Página | OPERACIONAL | — |
| BINARIO | BLOB | Arquivo de Mídia da Página | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
