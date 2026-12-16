# 📊 Tabela: PCLICITTIPODOCUMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTIPODOCUMENTO | NUMBER(6,0) | Codigo do tipo de documento | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(80) | Descrição do documento | OPERACIONAL | — |
| TIPOREFERENCIA | VARCHAR2(1) | Referencia do documento(Ex: E-Empresa) | OPERACIONAL | — |
| INCLUIRLISTAPRECOCOT | VARCHAR2(1) | Inclusao lista | OPERACIONAL | — |
| USOHABILITACAO | VARCHAR2(1) | Uso da Habilitação | OPERACIONAL | — |
| USOPROPOSTA | VARCHAR2(1) | Uso da proposta | OPERACIONAL | — |
| USOCREDENCIAMENTO | VARCHAR2(1) | Uso do credenciamento | OPERACIONAL | — |
| ORDEMIMPRESSAO | NUMBER(3,0) | Ordem da impressão | OPERACIONAL | — |
| ORDEMIMPHABILITACAO | NUMBER(3,0) | Ordem da habilitação | OPERACIONAL | — |
| ORDEMIMPPROPOSTA | NUMBER(3,0) | Ordem da proposta | OPERACIONAL | — |
| ORDEMIMPCREDENCIAMENTO | NUMBER(3,0) | Ordem do credenciamento | OPERACIONAL | — |
| USOTECNICO | VARCHAR2(1) | Fins uso tecnico | OPERACIONAL | — |
| USOPOSLICITACAO | VARCHAR2(1) | Uso após licitação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
