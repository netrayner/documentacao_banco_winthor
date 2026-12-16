# 📊 Tabela: PCRELITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODITEM | NUMBER(8,0) | Código do Item. | CHAVE PRIMÁRIA (PK) | — |
| CODGRUPO | NUMBER(8,0) | Código do Grupo. | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem do Item. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(80) | Descrição. | OPERACIONAL | — |
| TIPOMOVIMENTO | VARCHAR2(1) | Tipo Movimento. | OPERACIONAL | — |
| CRITERIO_ESPECIE | VARCHAR2(2) | Critério Espécie | OPERACIONAL | — |
| CRITERIO_SERIE | VARCHAR2(2) | Indica o critério série | OPERACIONAL | — |
| CRITERIO_TIPOPESSOA | VARCHAR2(1) | Critério Tipo Pessoa | OPERACIONAL | — |
| CRITERIO_OPERACAO | VARCHAR2(1) | Critério Operação | OPERACIONAL | — |
| CRITERIO_CFOP | VARCHAR2(10) | Critério CFOP | OPERACIONAL | — |
| LISTA_CFOP | VARCHAR2(80) | Lista de CFOPs | OPERACIONAL | — |
| CRITERIO_ALIQUOTA | VARCHAR2(10) | Critério Aliquota | OPERACIONAL | — |
| LISTA_ALIQUOTA | VARCHAR2(80) | Lista de Alíquotas. | OPERACIONAL | — |
| VLCONTABILMANUAL | NUMBER(16,2) | Vl.Contábil Manual. | OPERACIONAL | — |
| VLBASEMANUAL | NUMBER(16,2) | Vl.Base Manual. | OPERACIONAL | — |
| VLICMSMANUAL | NUMBER(16,2) | Vl.ICMS Manual. | OPERACIONAL | — |
| EXPRESSAO_VLICMS | VARCHAR2(200) | Indica o campo que guarda a expressão de ICMS. | OPERACIONAL | — |
| EXPRESSAO_VLBASE | VARCHAR2(200) | Indica o campo que guarda a expressão da base de calculo. | OPERACIONAL | — |
| EXPRESSAO_VLCONTABIL | VARCHAR2(200) | Indica o campo que guarda a expressão do valor contábil. | OPERACIONAL | — |
| NEGATIVO | VARCHAR2(1) | Indica se converte o valor em negativo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
