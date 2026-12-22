# 📊 Tabela: PCINTEGRACAOVARIAVEISTEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| CHAVE | VARCHAR2(100) | Armazena a chave | OPERACIONAL | — |
| VALOR | VARCHAR2(255) | Armazena o valor | OPERACIONAL | — |
| IDREQUISICAO | VARCHAR2(100) | Armazena o id de requisição | OPERACIONAL | — |
| ENCERRADO | VARCHAR2(1) | Valor N para lote não encerrado e S para lote encerrado | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Chave extrangeira para a tabela de rota serviço | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| IDREQUISICAOENVIO | VARCHAR2(100) | Armazena o id de requisição para envio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
