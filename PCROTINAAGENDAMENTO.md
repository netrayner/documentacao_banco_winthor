# 📊 Tabela: PCROTINAAGENDAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(6,0) | Codigo da rotina de agendamento | CHAVE PRIMÁRIA (PK) | — |
| PATH | VARCHAR2(100) | Caminho do executável que será utilizado | OPERACIONAL | — |
| EXECUTAPORLOJA | VARCHAR2(1) | Responsável por indicar que  será organizado por filial | OPERACIONAL | — |
| EXECUTAPORTIMEZONE | VARCHAR2(1) | Responsável por indicar que será organizado por timezone | OPERACIONAL | — |
| CODMODULO | NUMBER(4,0) | Código de identificação do módulo | CHAVE ESTRANGEIRA (FK) | [PCMODULO](PCMODULO.md) |

---
*Documentação gerada automaticamente.*
