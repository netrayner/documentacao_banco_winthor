# 📊 Tabela: PCCONTROLECONSINCO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(20,0) | Código sequencial | CHAVE PRIMÁRIA (PK) | [PCTIPOPROCESSOCONSINCO](PCTIPOPROCESSOCONSINCO.md) |
| CODPROCESSO | NUMBER(20,0) | ID do processo da tabela PCTIPOPROCESSOCONSINCO | OPERACIONAL | — |
| ULTIMAEXECUCAO | TIMESTAMP(6) | Horário da última execução | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | [S]Subida [D]Descida | OPERACIONAL | — |
| OBJETOREFERENCIA | VARCHAR2(200) | Objeto de banco a ser executado | OPERACIONAL | — |
| PRECEDENCIA | NUMBER(3,0) | Identificador de ordem de execução | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indicativo para execução | OPERACIONAL | — |
| DTCRIACAO | TIMESTAMP(6) | Data da criação | OPERACIONAL | — |
| DTALTERACAO | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| PROCESSANDO | VARCHAR2(1) | Indica que a função de sincronização está processando | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(60) | Descrição do processo a ser executado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
