# 📊 Tabela: PCEMBALAGEMVIRTUAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(4) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(18,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(18,0) | Código de barras | CHAVE PRIMÁRIA (PK) | — |
| QTUNIT | NUMBER(18,6) | Quantidade unitária por embalagem | OPERACIONAL | — |
| QTMINIMAATACADO | NUMBER(18,6) | Gatilho de atacado | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
