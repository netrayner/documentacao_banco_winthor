# 📊 Tabela: PCPARCELASC

> **Descrição (Oracle):** Tabela de Cabeçalho das Parcelas .

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPARCELA | NUMBER(6,0) | Código sequêncial. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descrição sobre o nome da parcela ou condição de pagamento. | OPERACIONAL | — |
| TIPOPARCELA | VARCHAR2(2) | Prazo determinado) / AV (A vista) / PF (Prazo Fixo). | OPERACIONAL | — |
| QTDMAXPARCELA | NUMBER(3,0) | Número de parcelas que virá ser defino pelo cadastro da PCConsum, podendo ser apenas menor que está. | OPERACIONAL | — |
| DIFPARCELA | VARCHAR2(1) | Diferença da parcela será considera na: P-Primeira parcela ou U-Ultima parcela. | OPERACIONAL | — |
| DIABASE | NUMBER(2,0) | De 1 a 30 dias quando for tipo PF. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data atual do cadastro do registro. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Quando tentar excluir, e já existir dados, gravar a data de exclusão para desabilitar esta condição. | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(10,0) | Funcionário que cadastrou o registro. | OPERACIONAL | — |
| CODFUNCALT | NUMBER(10,0) | Funcionário que alterou o registro. | OPERACIONAL | — |
| CODROTINA | NUMBER(10,0) | Rotina que alterou/criou o registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
