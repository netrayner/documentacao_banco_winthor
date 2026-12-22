# 📊 Tabela: PCRESTRICAOAVANCADACONFIG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFIG | NUMBER(4,0) | Código da configuração | CHAVE PRIMÁRIA (PK) | — |
| TABELA | VARCHAR2(100) | Nome da tabela da configuração | OPERACIONAL | — |
| CAMPO | VARCHAR2(100) | Nome do campo da tabela da configuração | OPERACIONAL | — |
| TIPOCAMPO | VARCHAR2(20) | Tipo do campo da tabela da configuração | OPERACIONAL | — |
| NOMELIVRE | VARCHAR2(150) | Nome do campo da tabela que será apresentado na rotina 3391 | OPERACIONAL | — |
| VISIVELFILTRO | VARCHAR2(1) | Se a configuração será visível para ser filtrado na rotina 3391 | OPERACIONAL | — |
| TABELAPESQUISA | VARCHAR2(100) | Nome da tabela de pesquisa para buscar a informação da configuração | OPERACIONAL | — |
| CAMPOPESQUISA | VARCHAR2(100) | Nome do campo da tabela de pesquisa para buscar a informação da configuração | OPERACIONAL | — |
| DESCRICAOPESQUISA | VARCHAR2(100) | Nome do campo de descrição na tabela de pesquisa para buscar a informação da configuração | OPERACIONAL | — |
| CODROTULO | VARCHAR2(40) | Código do rotulo contendo os tipos de dados da configuração | OPERACIONAL | — |
| CONDICAO | VARCHAR2(1) | Se a configuração está disponível na aba "Condição" do cadastro de restrição da rotina 3391 | OPERACIONAL | — |
| REGRAEXCECAO | VARCHAR2(1) | Se a configuração está disponível nas abas "Regra" e "Exceção" do cadastro de restrição da rotina 3391 | OPERACIONAL | — |
| GRUPO | VARCHAR2(100) | Nome do grupo de informações | OPERACIONAL | — |
| NOMEPARAMETRO | VARCHAR2(100) | Nome do parâmetro de entrada para processamento | OPERACIONAL | — |
| CODIGONIVEL | NUMBER(4,0) | Código do nível para busca das informações no último nível | OPERACIONAL | — |
| TIPOVALIDACAO | VARCHAR2(1) | Tipo de validação para definir se a mesma é individual ou com os dados consolidados | OPERACIONAL | — |
| CHAVEMULTIPLA | VARCHAR2(100) | Chave múltipla para tabelas que tem em sua composição mais de um campo para a chave primária | OPERACIONAL | — |
| CRITERIOPESQUISA | VARCHAR2(1000) | Critério de Pesquisa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
