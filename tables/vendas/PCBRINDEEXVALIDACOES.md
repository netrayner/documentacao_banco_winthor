# 📊 Tabela: PCBRINDEEXVALIDACOES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBREX | NUMBER(6,0) | Código da campanha. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(2) | Tipo do objeto a ser validado, "P"roduto, "D"epartamento, "S"eção, Grupos de Produtos "GP", "F"ornecedor, Produto Principal "PP", "VL" Valor Total, "QT" Qtde Total e "PE" Peso Total. | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER(6,0) | Código do objeto a ser validado. | CHAVE PRIMÁRIA (PK) | — |
| TIPOVALOR | VARCHAR2(2) | Tipo do valor a ser comparado, "VL" valor, "QT" quantidade e "PE" peso. | CHAVE PRIMÁRIA (PK) | — |
| VLMIN | NUMBER(18,6) | Valor minímo. | OPERACIONAL | — |
| VLMAX | NUMBER(18,6) | Valor máximo. | OPERACIONAL | — |
| GRUPOREGRA | NUMBER(6,0) | Código do grupo da regra. | CHAVE PRIMÁRIA (PK) | — |
| QTMINREGRASATENDER | NUMBER(6,0) | Qtde minima de de regras que a validação deve atender. | OPERACIONAL | — |
| GRPREGRACAMP | VARCHAR2(1) | Grupo de regra da campanha. | OPERACIONAL | — |
| BASECALCULO | VARCHAR2(2) | Base de cálculo, "PS" Preço sem imposto e "PC" Preço com Imposto. | OPERACIONAL | — |
| CODFILIALEMB | VARCHAR2(2) | Código da filial da embalagem | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código da embalagem | OPERACIONAL | — |
| PRECOSEMIMPOSTO | VARCHAR2(2) | Define se campanhas por valor utilizarão o preço sem impostos para apuração do brinde | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
