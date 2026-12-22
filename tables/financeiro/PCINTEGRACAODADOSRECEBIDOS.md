# 📊 Tabela: PCINTEGRACAODADOSRECEBIDOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela. | CHAVE PRIMÁRIA (PK) | — |
| IDROTASERVICO | NUMBER(10,0) | Chave extrangeira referente a tabela de rota serviço | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| DADOSRECEBIDOS | CLOB | Armazera os dados recebidos da requisição | OPERACIONAL | — |
| DATACRIACAO | DATE | Armazeda a data de criação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
