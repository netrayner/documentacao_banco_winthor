# 📊 Tabela: PCONBOARDDIVCONTENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDCONTENT | NUMBER(6,0) | Código do Conteúdo | CHAVE PRIMÁRIA (PK) | — |
| IDDIV | NUMBER(6,0) | Código da DIV a qual o Conteúdo pertence FK | OPERACIONAL | — |
| SEQUENCIA | NUMBER(6,0) | Sequencia do Conteúdo | OPERACIONAL | — |
| COMPONENTE | VARCHAR2(20) | Identificação do Componente | OPERACIONAL | — |
| BASE64I | CLOB | Ícone Principal do Conteúdo | OPERACIONAL | — |
| BASE64II | CLOB | Ícone Secundário do Componente | OPERACIONAL | — |
| TITULO | VARCHAR2(200) | Título do Conteúdo | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Descrição do Conteúdo | OPERACIONAL | — |
| OBSERVACAOI | VARCHAR2(300) | Observação I | OPERACIONAL | — |
| OBSERVACAOII | VARCHAR2(300) | Observação II | OPERACIONAL | — |
| ACAO | VARCHAR2(100) | Nome da Ação | OPERACIONAL | — |
| CHECKED | VARCHAR2(1) | Selecionado | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do Componente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
