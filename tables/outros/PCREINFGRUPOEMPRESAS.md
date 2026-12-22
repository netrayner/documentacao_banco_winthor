# 📊 Tabela: PCREINFGRUPOEMPRESAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(50) | Nome do grupo | OPERACIONAL | — |
| CODEMPRESAMATRIZ | VARCHAR2(2) | Código da empresa matriz | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CERTIFICADOA1 | BLOB | Certificificado digital A1 | OPERACIONAL | — |
| SENHACERTIFICADOA1 | VARCHAR2(70) | Senha do certificado digital A1 | OPERACIONAL | — |
| AMBIENTEWEBSERVICERF | NUMBER | Ambiente da webservice | OPERACIONAL | — |
| CERTIFICADODETRANSMISSAO | VARCHAR2(2) | Tipo do certificado de transmissao do REINF | OPERACIONAL | — |
| NUMEROSERIEA3 | VARCHAR2(50) | Numero de serie do certificado A3 | OPERACIONAL | — |
| SENHACERTIFICADOA3 | VARCHAR2(70) | Senha do certificado A3 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
