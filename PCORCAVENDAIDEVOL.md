# 📊 Tabela: PCORCAVENDAIDEVOL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Número de orçamento | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número sequêncial | OPERACIONAL | — |
| PVENDA | NUMBER(19,6) | Preço de Venda | OPERACIONAL | — |
| PTABELA | NUMBER(19,6) | Preço de Tabela | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade Devolvida | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código Barras | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código do ST | OPERACIONAL | — |
| NUMFICHA | NUMBER(10,0) | Número da Ficha | OPERACIONAL | — |
| DATADEVOL | DATE | Data da Devolução | OPERACIONAL | — |
| CODSUPERVLIBDEVOL | NUMBER(8,0) | Cód.Supervisor que autorizou | OPERACIONAL | — |
| CODUSUARIODEVOL | NUMBER(8,0) | Cód.Usuário Devolução | OPERACIONAL | — |
| CODUSUARIOPEDIDO | NUMBER(8,0) | Cód.Usuário Pedido | OPERACIONAL | — |
| NUMSEQIMPRESSAO | NUMBER(20,0) | Núm.Sequencial de Impressão | OPERACIONAL | — |
| CODIMP | NUMBER(6,0) | Cód.Impressora | OPERACIONAL | — |
| IMPRIMERESTAURANTE | VARCHAR2(1) | Deve Imprimir Restaurante | OPERACIONAL | — |
| IMPRESSORESTAURANTE | VARCHAR2(1) | Já foi impresso no restaurante | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Histórico da devolução | OPERACIONAL | — |
| DTENVIOSERVCARGA | DATE | Data de envio para o servidor de carga | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
