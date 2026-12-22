# 📊 Tabela: PCHIERARQUIAAPROVACAODETALHE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODHIERARQUIADETALHE | NUMBER(10,0) | Código Chave Primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODHIERARQUIA | NUMBER(10,0) | Código Chave Extrangeira para Hierarquia | CHAVE ESTRANGEIRA (FK) | [PCHIERARQUIAAPROVACAO](PCHIERARQUIAAPROVACAO.md) |
| CODSOLICITANTE | NUMBER(10,0) | Código do Solicitante | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código Chave Extrangeira para Centro Custo | CHAVE ESTRANGEIRA (FK) | [PCCENTROCUSTO](../fiscal/PCCENTROCUSTO.md) |
| TIPOSOLICITANTE | VARCHAR2(1) | Tipo Solicitante (F=funcionário, M=Motorista, V=Vendedor(RCA)) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
