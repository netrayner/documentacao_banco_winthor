# 📊 Tabela: PCREJEICAOSEFAZ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAHORA | DATE | Data Hora gravação | OPERACIONAL | — |
| TIPOEMISSAO | NUMBER(2,0) | Tipo de emissao do documento fiscal Produção ou Homologação | OPERACIONAL | — |
| TIPODOCFISCAL | VARCHAR2(20) | Tipo de documento fiscal emitido | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do caixa fiscal | OPERACIONAL | — |
| DATA | DATE | Data de emissão documento | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Numero do pedido de venda | OPERACIONAL | — |
| MSGREJEICAO | VARCHAR2(4000) | Mensagem de rejeição resumida | OPERACIONAL | — |
| MSGREJEICAO2 | CLOB | Mensagem de rejeição completa | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Código do operador de caixa | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | indica que o registro já foi enviado para o faturamento | OPERACIONAL | — |
| NUMPEDECFAUXILIAR | NUMBER(10,0) | Sequencial da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODREJEICAO | NUMBER(10,0) | Código da rejaição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
