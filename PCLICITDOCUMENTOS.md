# 📊 Tabela: PCLICITDOCUMENTOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDOCUMENTO | NUMBER(12,0) | Codigo Do Documento | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(200) | Descrição do documento | OPERACIONAL | — |
| CODTIPODOCUMENTO | NUMBER(6,0) | Codigo do tipo de documento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Codigo do fornecedor | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Codigo do produto | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Codigo do edital | OPERACIONAL | — |
| PROTOCOLO | VARCHAR2(200) | Protoloco do documento | OPERACIONAL | — |
| RETIRADA | DATE | Retirada do documento | OPERACIONAL | — |
| EMISSAO | DATE | Emissão do documento | OPERACIONAL | — |
| VALIDADE | DATE | Validade do documnto | OPERACIONAL | — |
| COPIAS | NUMBER(6,0) | Copias do documentos | OPERACIONAL | — |
| DIAS_AVISO | NUMBER(4,0) | Dias de aviso pro documento | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(250) | Observação do documento | OPERACIONAL | — |
| DESATIVADO | VARCHAR2(1) | Desativação do documento | OPERACIONAL | — |
| DTULTDESATIVACAO | DATE | Data da ultima desativação | OPERACIONAL | — |
| CODLICITGRUPOFORNEC | NUMBER(3,0) | Codigo do grupo de fornecedores | OPERACIONAL | — |
| RESPONSAVEL | NUMBER(8,0) | Responsavel pelo documento | OPERACIONAL | — |
| CODPERFIL | NUMBER(6,0) | Perfil do usuario pro documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
