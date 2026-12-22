# 📊 Tabela: PCINTEGRACAOERROREQUISICAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela. | CHAVE PRIMÁRIA (PK) | — |
| LAYOUTERROTRANSFORMADO | CLOB | Armazena layout de erro para transformação | OPERACIONAL | — |
| IDROTAERRO | NUMBER(10,0) | Armazena o id da rota de erro | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| IDROTAEXEC | NUMBER(10,0) | Armazenado o id da rota de execução | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| HTTPSTATUS | NUMBER(5,0) | Armazena o HTTP Status | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
