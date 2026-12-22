# 📊 Tabela: PCINTEGRADORA

> **Descrição (Oracle):** Integradoras do Operador Logístico e Pedidos Eletrônicos

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(30) | Descrição | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo de Força de Vendas (FV - Palm; OL - Operador Logístico; PE - Pedido Eletrônico) | OPERACIONAL | — |
| LAYOUT | NUMBER(2,0) | Código do Layout | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do Usuário | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação (A - Ativo; I - Inativo) | OPERACIONAL | — |
| DIRPEDIDO | VARCHAR2(200) | Diretório dos Arquivos de Pedidos | OPERACIONAL | — |
| DIRRETORNO | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Retorno | OPERACIONAL | — |
| DIRNOTAFISCAL | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Espelho de NF | OPERACIONAL | — |
| DIRBACKUP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedidos importados com sucesso | OPERACIONAL | — |
| DIRERRO | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedido com erros | OPERACIONAL | — |
| TIPOVALIDADESCEDIMAIOR | VARCHAR2(1) | Tipo de Validação do Desconto EDI a Maior (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| TIPOVALIDADESCEDIMENOR | VARCHAR2(1) | Tipo de Validação do Desconto EDI a Menor (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| TIPOVALIDAPRECOEDIMAIOR | VARCHAR2(1) | Tipo de Validação doPreço EDI a Maior (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| TIPOVALIDAPRECOEDIMENOR | VARCHAR2(1) | Tipo de Validação do Preço EDI a Menor (S - Sem Validação;   C - Conceder Desc. Condição; E - Conceder Desc. EDI; R - Rejeitar Item) | OPERACIONAL | — |
| UTILIZAREGRADESC100 | VARCHAR2(1) | Identificador se utiliza desconto 100% (S - Sim; N - Não) | OPERACIONAL | — |
| TIPOSELECAOCONDICAO | VARCHAR2(1) | Tipo de Seleção da Condição de Venda (A - Apontador da Condição; P - Prazo; C - Condição do Cliente) | OPERACIONAL | — |
| HOST | VARCHAR2(250) | Host FTP | OPERACIONAL | — |
| USERNAME | VARCHAR2(20) | Usuário FTP | OPERACIONAL | — |
| PASSWORD | VARCHAR2(20) | Senha FTP | OPERACIONAL | — |
| PORT | NUMBER(4,0) | Porta FTP | OPERACIONAL | — |
| PROXY_HOST | VARCHAR2(250) | Host FTP Proxy | OPERACIONAL | — |
| PROXY_USERNAME | VARCHAR2(20) | Usuário FTP Proxy | OPERACIONAL | — |
| PROXY_PASSWORD | VARCHAR2(20) | Senha FTP Proxy | OPERACIONAL | — |
| PROXY_PORT | NUMBER(4,0) | Porta FTP Proxy | OPERACIONAL | — |
| DIRPEDIDO_FTP | VARCHAR2(200) | Diretório dos Arquivos de Pedidos no FTP | OPERACIONAL | — |
| DIRRETORNO_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Retorno no FTP | OPERACIONAL | — |
| DIRNOTAFISCAL_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Espelho de NF no FTP | OPERACIONAL | — |
| DIRBACKUP_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedidos importados com sucesso no FTP | OPERACIONAL | — |
| DIRERRO_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedido com erros no FTP | OPERACIONAL | — |
| GERAPEDBLOQ | VARCHAR2(1) | Gera Pedidos com Status Bloqueado | OPERACIONAL | — |
| DIRDEVOLUCAO | VARCHAR2(200) | Diretório de Geração dos Arquivos de Devolução | OPERACIONAL | — |
| DIRDICIONARIO | VARCHAR2(200) | Diretório de Geração dos Dicionários | OPERACIONAL | — |
| SEQARQRET | NUMBER(6,0) | Sequência de Arquivo de Retorno | OPERACIONAL | — |
| ORIGEMPRECO | VARCHAR2(1) | Origem do Preço. | OPERACIONAL | — |
| EXPORTAXMLNFE | VARCHAR2(1) | Exporta XML NF-e (S/N). | OPERACIONAL | — |
| SEQVERSAO | NUMBER(4,0) | Seq. Controle de Versão. | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considera no Cálculo do Giro | OPERACIONAL | — |
| TIPOCAPTACAOPED | VARCHAR2(1) | Tipo de Captação dos Pedidos | OPERACIONAL | — |
| CODIGOPROJETO | VARCHAR2(15) | Código Projeto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
