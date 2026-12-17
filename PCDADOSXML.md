# 📊 Tabela: PCDADOSXML

> **Descrição (Oracle):** Tabela responsável por armazenar os dados conforme xml

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSITEM | NUMBER(18,0) | Sequencial da coluna conforme pcmov e pcmovcomple | CHAVE PRIMÁRIA (PK) | — |
| VPROD | NUMBER(22,6) | Valor Total Bruto dos Produtos ou Serviços | OPERACIONAL | — |
| VUNTRIB | NUMBER(22,10) | Valor Unitário de tributação | OPERACIONAL | — |
| VDESC | NUMBER(22,6) | Valor do Desconto | OPERACIONAL | — |
| VBC | NUMBER(22,6) | Valor da BC do ICMS | OPERACIONAL | — |
| VICMS | NUMBER(22,6) | Valor do ICMS | OPERACIONAL | — |
| VBCST | NUMBER(22,6) | Valor da BC do ICMS ST | OPERACIONAL | — |
| VICMSST | NUMBER(22,6) | Valor do ICMS ST | OPERACIONAL | — |
| VICMSDIF | NUMBER(22,6) | Valor do ICMS diferido | OPERACIONAL | — |
| CEAN | VARCHAR2(14) | GTIN (Global Trade Item Number) do produto, antigo código EAN ou código de barras | OPERACIONAL | — |
| CEANTRIB | VARCHAR2(14) | GTIN (Global Trade Item Number) da unidade tributável, antigo código EAN ou código de barras | OPERACIONAL | — |
| VOUTRO | NUMBER(22,6) | Outras despesas acessórias | OPERACIONAL | — |
| VICMSDESON | NUMBER(22,6) | Valor do ICMS desonerado | OPERACIONAL | — |
| VII | NUMBER(22,6) | Valor Imposto de Importação | OPERACIONAL | — |
| VFRETE | NUMBER(22,6) | Valor Total do Frete | OPERACIONAL | — |
| VSEG | NUMBER(22,6) | Valor Total do Seguro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
