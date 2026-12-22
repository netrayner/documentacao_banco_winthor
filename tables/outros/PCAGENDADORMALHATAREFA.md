# 📊 Tabela: PCAGENDADORMALHATAREFA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDADORMALHATAREFA | NUMBER(10,0) | Identificador da taela | CHAVE PRIMÁRIA (PK) | — |
| CODAGENDADORMALHA | NUMBER(10,0) | Código da malha de agendamento | CHAVE ESTRANGEIRA (FK) | [PCAGENDADORMALHA](PCAGENDADORMALHA.md) |
| CODAGENDADORTAREFA | NUMBER(10,0) | Código da tarefa a ser executada | CHAVE ESTRANGEIRA (FK) | [PCAGENDADORTAREFA](PCAGENDADORTAREFA.md) |
| PASSO | NUMBER(8,0) | Ordem de execução | OPERACIONAL | — |
| DELAY | NUMBER(8,0) | Tempo de espera para execução | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
