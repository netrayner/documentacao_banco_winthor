# 📊 Tabela: PCRENDIMENTOSPEDIRPF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICO | NUMBER(10,0) | Código do serviço | CHAVE PRIMÁRIA (PK) | — |
| CODTIPORENDIMENTO | NUMBER(10,0) | Código natureza do rendimento | CHAVE ESTRANGEIRA (FK) | [PCTIPORENDIMENTOSPEDIRPF](PCTIPORENDIMENTOSPEDIRPF.md) |
| VALORBRUTONF | NUMBER(14,2) | Valor total da nota fiscal | OPERACIONAL | — |
| VALORBASERENTENCAO | NUMBER(14,2) | Valor base de retenção IR | OPERACIONAL | — |
| PERCRETENCAO | NUMBER(14,2) | Percentual alíquota retenção IR | OPERACIONAL | — |
| VALORRETENCAO | NUMBER(14,2) | Valor retenção IR | OPERACIONAL | — |
| FCI | VARCHAR2(1) | Fundo ou Clube de Investimento | OPERACIONAL | — |
| DECIMOTERCEIRO | VARCHAR2(1) | 13° salário | OPERACIONAL | — |
| RRA | VARCHAR2(1) | Rendimentos Recebidos Acumuladamente | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(200) | Campo de observações | OPERACIONAL | — |
| ALUGUEL | VARCHAR2(1) | Define se o lançamento é para aluguel. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
