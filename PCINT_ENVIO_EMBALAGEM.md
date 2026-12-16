# 📊 Tabela: PCINT_ENVIO_EMBALAGEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDPRODUTO | NUMBER(12,0) | Chave Primária da Tabela de Produto | OPERACIONAL | — |
| BARRA | VARCHAR2(20) | Codigo de Barras da Embalagem | OPERACIONAL | — |
| DESCRREDUZIDO | VARCHAR2(2) | Descrição Reduzida da Embalagem - UN, CX | OPERACIONAL | — |
| DESCR | VARCHAR2(80) | Descrição da Embalagem | OPERACIONAL | — |
| APRESENTACAO | VARCHAR2(20) | Apresentação da Embalagem - "12 CX x 1 UN" | OPERACIONAL | — |
| FATORCONV | NUMBER(12,0) | Fator de Conversão para Controle do estoque na menor das unidades | OPERACIONAL | — |
| ALTURA | NUMBER(12,0) | Altura em MM | OPERACIONAL | — |
| LARGURA | NUMBER(12,0) | Largura em MM | OPERACIONAL | — |
| COMPRIMENTO | NUMBER(12,0) | Comprimento em MM | OPERACIONAL | — |
| COMPRA | VARCHAR2(1) | Embalagem de Compra | OPERACIONAL | — |
| VENDA | VARCHAR2(1) | Embalagem de Venda | OPERACIONAL | — |
| LASTRO | NUMBER(12,0) | Total de Unidades em uma camada do Palete | OPERACIONAL | — |
| QTDECAMADA | NUMBER(12,0) | Quantidade de Lastros do Palete | OPERACIONAL | — |
| PESOBRUTO | NUMBER(12,0) | Peso Bruto em GR | OPERACIONAL | — |
| PESOLIQUIDO | NUMBER(12,0) | Peso Líquido em GR | OPERACIONAL | — |
| SU | NUMBER(12,0) | Quantidade da sub-unidade | OPERACIONAL | — |
| EMPMAX | NUMBER(12,0) | Empilhamento Máximo | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Ativo | OPERACIONAL | — |
| ETIQUETA | VARCHAR2(1) | Imprimir Etiqueta de Cód. Barras no recebimento | OPERACIONAL | — |
| CAIXAFECHADA | VARCHAR2(1) | Indica se é caixa fechada | OPERACIONAL | — |
| CONTROLAESTOQUE | VARCHAR2(1) | indica se controla estoque | OPERACIONAL | — |
| SEQEMB | NUMBER(10,0) | numero da embalagem | OPERACIONAL | — |
| PRECADASTRO | VARCHAR2(1) | Cadastro parcial do produto | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
