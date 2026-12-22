# 📊 Tabela: PCPARAMNPS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| URLBASE | VARCHAR2(100) | Url base da API do NPS | OPERACIONAL | — |
| CHAVE_AUTENTICACAO | VARCHAR2(255) | Hash de autenticação da API do NPS | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se está com integração com NPS ativo | OPERACIONAL | — |
| DATA_ERRO | DATE | Data do último erro retornado pela API. Qualquer retorno diferente de 0200 | OPERACIONAL | — |
| TEMPO_INATIVIDADE | NUMBER(5,0) | Tempo, em horas, que a integração ficará inoperante a partir da data/hora do último erro | OPERACIONAL | — |
| LOG_ERRO | VARCHAR2(2000) | Campo responsável por gravar o log de erro para verificação da causa do erro. | OPERACIONAL | — |
| NOME | VARCHAR2(30) | Nome do parâmetro | OPERACIONAL | — |
| TEMPOPROXIMAREQUISICAO | NUMBER(5,0) | Tempo em horas para fazer a próxima requisição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
