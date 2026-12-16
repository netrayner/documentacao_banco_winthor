# 📊 Tabela: PCINTEGRAECOMMERCE_LAYOUTI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLAYOUT | NUMBER(6,0) | Código do layout referente a tabela PCINTEGRAECOMMERCE_LAYOUTC | CHAVE PRIMÁRIA (PK) | [PCINTEGRAECOMMERCE_LAYOUTC](PCINTEGRAECOMMERCE_LAYOUTC.md) |
| TIPO | VARCHAR2(25) | Tipo de configuração disponível (CREDENCIAIS, CONFIGURACOES) | CHAVE PRIMÁRIA (PK) | — |
| CAMPO | VARCHAR2(50) | Nome do campo a ser utilizado na integração | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(200) | Descrição livre | OPERACIONAL | — |
| TIPOCAMPO | VARCHAR2(20) | Coluna utilizada por rotina Delphi, indica o tipo do campo para exibição de input (ex: VARCHAR2, NUMBER) | OPERACIONAL | — |
| OBRIGATORIO | VARCHAR2(1) | Coluna utilizada por rotina Delphi para sinalizar se o campo é obrigatório | OPERACIONAL | — |
| ORDEMEXIBICAO | NUMBER(5,0) | Coluna utilizada por rotina Delphi, indica a ordem de exibição dos campos | OPERACIONAL | — |
| EDITAVEL | VARCHAR2(1) | Coluna utilizada por rotina Delphi, indica se o campo é editável | OPERACIONAL | — |
| VISIVEL | VARCHAR2(1) | Coluna utilizada por rotina Delphi, indica se o campo é visível | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
