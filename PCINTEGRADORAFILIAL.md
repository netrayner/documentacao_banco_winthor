# 📊 Tabela: PCINTEGRADORAFILIAL

> **Descrição (Oracle):** Configuração das Integradoras de Operador Logístico e Pedidos Eletrônicos por Filial

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| IDENTIFICADORFILIAL | VARCHAR2(50) | Identificador Filial no Nome do Arquivo | OPERACIONAL | — |
| DIRPEDIDO | VARCHAR2(200) | Diretório dos Arquivos de Pedidos | OPERACIONAL | — |
| DIRRETORNO | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Retorno | OPERACIONAL | — |
| DIRNOTAFISCAL | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Espelho de NF | OPERACIONAL | — |
| DIRBACKUP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedidos importados com sucesso | OPERACIONAL | — |
| DIRERRO | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedido com erros | OPERACIONAL | — |
| HOST | VARCHAR2(250) | Host FTP | OPERACIONAL | — |
| USERNAME | VARCHAR2(20) | Usuário FTP | OPERACIONAL | — |
| PASSWORD | VARCHAR2(20) | Senha FTP | OPERACIONAL | — |
| PORT | NUMBER(4,0) | Porta FTP | OPERACIONAL | — |
| DIRPEDIDO_FTP | VARCHAR2(200) | Diretório dos Arquivos de Pedidos no FTP | OPERACIONAL | — |
| DIRRETORNO_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Retorno no FTP | OPERACIONAL | — |
| DIRNOTAFISCAL_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Espelho de NF no FTP | OPERACIONAL | — |
| DIRBACKUP_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedidos importados com sucesso no FTP | OPERACIONAL | — |
| DIRERRO_FTP | VARCHAR2(200) | Diretório onde serão gerados os Arquivos de Pedido com erros no FTP | OPERACIONAL | — |
| DIRDEVOLUCAO | VARCHAR2(200) | Diretório de Geração dos Arquivos de Devolução | OPERACIONAL | — |
| CODFILIALVAN | VARCHAR2(20) | Código da Filial na VAN | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
