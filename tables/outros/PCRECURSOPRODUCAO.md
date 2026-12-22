# 📊 Tabela: PCRECURSOPRODUCAO

> **Descrição (Oracle):** Tabela de recursos de produção

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| IDRECURSO | NUMBER(10,0) | Identificação (Código) do recurso | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(1) | Tipo de Recurso (Máquina/Homem) | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do Recurso | OPERACIONAL | — |
| CUSTOHORA | NUMBER(18,6) | Custo por hora do recurso | OPERACIONAL | — |
| CAPACIDADEHORA | NUMBER(18,6) | Capacidade Produtiva do Recurso | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação cadastral do recurso | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação para o recurso | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
