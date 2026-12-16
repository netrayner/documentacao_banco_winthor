# 📊 Tabela: PCINT_ENVIO_CONTROLEAVARIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CNPJDEPOSITANTE | VARCHAR2(20) | CNPJ do depositante do produto | OPERACIONAL | — |
| CODPRODUTO | VARCHAR2(20) | Codigo do produto | OPERACIONAL | — |
| PRODUTO | VARCHAR2(80) | Descrição do produto | OPERACIONAL | — |
| BARRA | VARCHAR2(32) | Código de barra da embalagem do produto | OPERACIONAL | — |
| ESTADO | VARCHAR2(1) | Estado do produto. D - Danificado, T - Truncado/Vencido | OPERACIONAL | — |
| QTDE | NUMBER(12,0) | Quantidade do controle de avaria | OPERACIONAL | — |
| NUMEROLOTE | VARCHAR2(20) | Identificador do lote do produto | OPERACIONAL | — |
| IDCONTROLEAVARIA | NUMBER(12,0) | Indica o id do controle de avaria | OPERACIONAL | — |
| TIPOMOVTO | VARCHAR2(1) | Indica o tipo da movimentacao. E - Entrada, S - Saida | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação do lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
