# 📊 Tabela: PCFILTROAVANCADOCONFIG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFIG | NUMBER(4,0) | Código da configuração | CHAVE PRIMÁRIA (PK) | — |
| GRUPO | VARCHAR2(100) | Nome do grupo de informações (Agrupador dos dados da rotina) | OPERACIONAL | — |
| TABELA | VARCHAR2(100) | Nome da tabela de configuração (Ex: PCPRODUT) | OPERACIONAL | — |
| CAMPO | VARCHAR2(100) | Nome do campo da tabela de configuração (Ex: CODFORNEC) | OPERACIONAL | — |
| TIPOCAMPO | VARCHAR2(20) | Tipo do campo da tabela de configuração (Ex: NUMBER) | OPERACIONAL | — |
| NOMEPARAMETRO | VARCHAR2(100) | Nome do parâmetro da tabela de configuração (Quando é chave simples. Ex: CODPROD) | OPERACIONAL | — |
| CHAVEMULTIPLA | VARCHAR2(100) | Chave múltipla da tabela de configuração (Quando tem chave múltipla. Ex: CODPROD;CODFILIAL) | OPERACIONAL | — |
| NOMELIVRE | VARCHAR2(150) | Nome livre apresentado nas pesquisas da rotina (Editável pelo usuário) | OPERACIONAL | — |
| VISIVELFILTRO | VARCHAR2(1) | Visível no filtro de pesquisa da rotina (Editável pelo usuário) | OPERACIONAL | — |
| VISIVELCONDICAO | VARCHAR2(1) | Visível nas condições dos filtros avançados (Editável pelo usuário) | OPERACIONAL | — |
| VISIVELREGRAEXCECAO | VARCHAR2(1) | Visível nas regras e exceções dos filtros avançados (Editável pelo usuário) | OPERACIONAL | — |
| TABELAPESQUISA | VARCHAR2(100) | Nome da tabela de pesquisa para o campo de configuração (Ex: PCFORNEC) | OPERACIONAL | — |
| CAMPOPESQUISA | VARCHAR2(100) | Nome do campo da tabela de pesquisa para o campo de configuração (Ex: CODFORNEC) | OPERACIONAL | — |
| DESCRICAOPESQUISA | VARCHAR2(100) | Nome do campo de descrição da coluna de pesquisa para o campo de configuração (Ex: FORNECEDOR) | OPERACIONAL | — |
| CRITERIOPESQUISA | VARCHAR2(1000) | Critério de resultado da tabela de pesquisa para o campo de configuração (Ex: DTEXCLUSAO IS NULL) | OPERACIONAL | — |
| ROTULOPESQUISA | VARCHAR2(40) | Rótulo de pesquisa para o campo de configuração (Ex: SIMNAO da tabela PCROTULO) | OPERACIONAL | — |
| CODIGONIVEL | NUMBER(4,0) | Código do nível para o campo de configuração | OPERACIONAL | — |
| TIPOVALIDACAO | VARCHAR2(1) | Tipo de validação do campo de configuração (Ex: Individual e Consolidado) | OPERACIONAL | — |
| FORMULASQL | CLOB | Fórmula em SQL para o cálculo do filtro configurado. | OPERACIONAL | — |
| TIPOPARAMETRO | VARCHAR2(100) | Tipo de dados dos parâmetros | OPERACIONAL | — |
| DETALHEFORMULASQL | CLOB | Detalhamento da fórmula em SQL (campo FORMULASQL) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
