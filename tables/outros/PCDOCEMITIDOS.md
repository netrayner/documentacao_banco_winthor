# 📊 Tabela: PCDOCEMITIDOS

> **Descrição (Oracle):** Tabela de docto emitidos no cupom.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa. | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do emissor de cupom fiscal. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(20) | Número de série do equipamento. | OPERACIONAL | — |
| DATA | DATE | Data de emissão. | OPERACIONAL | — |
| MFADICIONAL | VARCHAR2(1) | Letra indicativa de MF adicional. | OPERACIONAL | — |
| MODELOECF | VARCHAR2(20) | Modelo do emissor de cupom fiscal. | OPERACIONAL | — |
| NUMEROUSUARIO | NUMBER(4,0) | Número do usuário do cupom fiscal. | OPERACIONAL | — |
| COO | NUMBER(6,0) | Contador de ordem de operação do cupom. | OPERACIONAL | — |
| GNF | NUMBER(6,0) | Contador geral de operação não fiscal. | OPERACIONAL | — |
| GRG | NUMBER(6,0) | Contador geral de relatório gerencial. | OPERACIONAL | — |
| CDC | NUMBER(6,0) | Ccontador de comprovante de débito e crédito. | OPERACIONAL | — |
| DENOMINACAO | VARCHAR2(2) | Símbolo referente ao doc.fiscal. | OPERACIONAL | — |
| HORA | VARCHAR2(6) | Hora final de emissão. | OPERACIONAL | — |
| EXPORTOU | VARCHAR2(1) | Exportado. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| DATAHORAEMISSAO | DATE | Data e hora de emissão de documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
