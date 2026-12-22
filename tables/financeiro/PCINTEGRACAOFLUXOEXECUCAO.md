# 📊 Tabela: PCINTEGRACAOFLUXOEXECUCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ORDEMEXECUCAO | NUMBER(5,0) | Armazena a ordem para execução | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Chave estrangeira com referência para a tabela de rota serviço | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| IDINTEGRACAOCLASSEMETODO | NUMBER(10,0) | Armazena o ID da classe/metodo | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOCLASSEMETODO](../outros/PCINTEGRACAOCLASSEMETODO.md) |
| IDFLUXO | NUMBER(5,0) | Armazena o id do fluxo | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Armazena o status do fluxo | OPERACIONAL | — |
| IDDEPENDENTE | NUMBER(10,0) | Armazena o ID dependente para vincular a rota de envio a rota de busca | OPERACIONAL | — |
| DTULTALTER | DATE | Armazena a data de última alteração | OPERACIONAL | — |
| CODEMPALTER | VARCHAR2(40) | Armazena o código emp alteração | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(80) | Armazena a descrição do fluxo | OPERACIONAL | — |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| EVENTO | VARCHAR2(1) | Indica se o fluxo será executado por um evento ou não; | OPERACIONAL | — |
| INTERVALOSEGUNDOS | NUMBER(10,0) | Intervalo de Tempo (em segundos) entre as Execuções. | OPERACIONAL | — |
| EXPURGODIAS | NUMBER(3,0) | Quantidade de dias minimo para execucao do Expurgo Individual por Fluxo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
