# 📊 Tabela: PCLAYOUTCOB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER | Código layout de cobrança magnética | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição layout de cobrança magnética | OPERACIONAL | — |
| REMESSA | VARCHAR2(1) | É remessa? | OPERACIONAL | — |
| PROCESSO | NUMBER | Processo? | OPERACIONAL | — |
| TAMLINHA | NUMBER | Tamanho da linha | OPERACIONAL | — |
| POSSUIERROS | VARCHAR2(1) | Possui erros? | OPERACIONAL | — |
| POSSUIHEADERTRAILERLOTE | VARCHAR2(1) | Possui header, trailer e lote? | OPERACIONAL | — |
| FORMATACAOTEXTO | NUMBER | Formatação dos textos usada na geração do arquivo | OPERACIONAL | — |
| FORMATACAOINTEIRO | NUMBER | Formatação dos números sem casas decimais usada na geração do arquivo | OPERACIONAL | — |
| FORMATACAOFLOAT | NUMBER | Formatação dos números com decimais usada na geração do arquivo | OPERACIONAL | — |
| FORMATACAODATA | NUMBER | Formatação das datas usada na geração do arquivo | OPERACIONAL | — |
| GERARLINHABRANCO | VARCHAR2(1) | Gerar última linha do arquivo de Remessa em branco. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
