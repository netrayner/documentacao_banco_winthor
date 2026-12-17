# 📊 Tabela: PCCLIENTENDENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código Cliente. | CHAVE PRIMÁRIA (PK) | — |
| CODENDENTCLI | NUMBER(6,0) | Código Endereço de Entrega. | CHAVE PRIMÁRIA (PK) | — |
| CODBAIRROENT | NUMBER(6,0) | Código Bairro de Entrega. | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Bairro de entrega. | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Município de entrega. | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Estado de entrega. | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | Cep de Entrega. | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Endereço de entrega. | OPERACIONAL | — |
| COMPLEMENTOENT | VARCHAR2(60) | Complemento de entrega. | OPERACIONAL | — |
| CODPRACAENT | NUMBER(6,0) | Código praça de entrega . | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Número do endereço de entrega | OPERACIONAL | — |
| CODMUNICIPIO | NUMBER(10,0) | Código do municipio | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da cidade | OPERACIONAL | — |
| PONTOREFER | VARCHAR2(80) | Ponto de referência | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Longitude | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Latitude | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão endereço de entrega | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Código do funcionário que cadastrou | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do último funcionário que alterou | OPERACIONAL | — |
| DTCAD | DATE | Data do cadastro | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | OBSERVAÇÃO | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da Região ¿ Caso sistema trabalhe com tributação por endereço de entrega, e não utilize tributação por UF, no momento do cálculo dos impostos, será utilizada a região do endereço de entrega para impostos. | OPERACIONAL | — |
| FANTASIA | VARCHAR2(100) | Identificação da empresa onde é a entrega | OPERACIONAL | — |
| CODSEQEND | NUMBER(8,0) | Código sequencial de identificação de endereço | OPERACIONAL | — |
| DTSYNCPATHFIND | DATE | Indica a Data de Sincronização com o Path Find | OPERACIONAL | — |
| FONERECEBEDOR | NUMBER(14,0) | Telefone Recebedor | OPERACIONAL | — |
| CODPAISRECEBEDOR | NUMBER(6,0) | Codigo Pais | OPERACIONAL | — |
| RAZAORECEBEDOR | VARCHAR2(60) | Razão Social | OPERACIONAL | — |
| EMAILRECEBEDOR | VARCHAR2(60) | E-mail | OPERACIONAL | — |
| CEPRECEBEDOR | VARCHAR2(9) | CEP Recebedor | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| APELIDOUNIDADE | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| IERECEBEDOR | NUMBER(15,0) | IE do recebedor ¿ Inscrição estadual do Recebedor da mercadoria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
