# 📊 Tabela: PCOSVEICULO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOSVEICULO | NUMBER(6,0) | Código do veiculo | OPERACIONAL | — |
| PLACA | VARCHAR2(10) | Numero da placa do veiculo | OPERACIONAL | — |
| CODOSMODELO | NUMBER(6,0) | Código do modelo do veiculo | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do veiculo | OPERACIONAL | — |
| CODOSCOMBUSTIVEL | NUMBER(1,0) | Código do combustivel do veiculo | OPERACIONAL | — |
| MOTOR | VARCHAR2(50) | Descrição do motor do veiculo | OPERACIONAL | — |
| OBS | VARCHAR2(2000) | campo para observações | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
