# 📊 Tabela: PCMENUITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | VARCHAR2(50) | Função geral do elemento. Ex : Cadastros | OPERACIONAL | — |
| INDICE | NUMBER(8,0) | Classificação de em qual grupo o elemento se encontra | OPERACIONAL | — |
| TIPO | VARCHAR2(50) | Categoria do elemento. Ex: Rotina,Pagina | OPERACIONAL | — |
| VALOR | VARCHAR2(50) | Valor expressado pelo elemento. Ex : 6001, Comprar | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(50) | Observações gerais de ajuda, a respeito do elemento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
