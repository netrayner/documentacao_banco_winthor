# 📊 Tabela: PCDELEGACAOATIVIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDELEGACAO | NUMBER(10,0) | Código Chave Primária da Delegação | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| TIPOOPERACAO | VARCHAR2(1) | Tipo Operação (A = Adiantamento, P = Prestação) | OPERACIONAL | — |
| TIPOFUNCRESPLANCAMENTO | VARCHAR2(1) | Tipo Funcionário (F=funcionário, M=Motorista, V=Vendedor(RCA)) | OPERACIONAL | — |
| CODRESPLANCAMENTO | NUMBER(8,0) | Código do Responsável pelo lançamento | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |

---
*Documentação gerada automaticamente.*
