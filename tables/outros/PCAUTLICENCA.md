# 📊 Tabela: PCAUTLICENCA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente PC | CHAVE PRIMÁRIA (PK) | — |
| IDBANCOPRODUCAO | VARCHAR2(50) | ID do banco de dados de produção | OPERACIONAL | — |
| IDBANCOTESTE | VARCHAR2(50) | ID do banco de dados de teste | OPERACIONAL | — |
| DTCNPJ | DATE | Data de expiração do CNPJ não registros na PC | OPERACIONAL | — |
| PERIODICIDADE | NUMBER(6,0) | Periodicidade que será feito a atualização dos dados da licença no cliente | OPERACIONAL | — |
| TIPOCLIENTE | VARCHAR2(15) | Tipo de cliente / Categoria | OPERACIONAL | — |
| TIPOVERSAO | NUMBER(1,0) | Tipo da versão das rotintas (Aberto/Fechado) | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(60) | Razão social do cliente | OPERACIONAL | — |
| NOMEFANTASIA | VARCHAR2(40) | Nome fantasia | OPERACIONAL | — |
| CIDADE | VARCHAR2(15) | Cidade | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTEXPIRACAO | DATE | Data Expiração | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| DLLGERADORA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| IDBANCOTESTE2 | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
