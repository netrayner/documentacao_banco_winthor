# 📊 Tabela: PCTRIBUTNCM

> **Descrição (Oracle):** Tabela de tributação por NCM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NCM | VARCHAR2(15) | Nomeclatura comum Mercosul | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descrição | OPERACIONAL | — |
| PERCIPIVENDA | NUMBER(22,10) | % de IPI (imposto produtos industrializados) | OPERACIONAL | — |
| PASSELIVRE | VARCHAR2(1) | Passe Livre | OPERACIONAL | — |
| CODPASSEFISCAL | NUMBER(22,8) | Código passe fiscal | OPERACIONAL | — |
| VLPAUTAIPIVENDA | NUMBER(22,18) | Valor Pauta de IPI na venda | OPERACIONAL | — |
| VLIPIPORKGVENDA | NUMBER(22,18) | Valor de IPI por Kilo | OPERACIONAL | — |
| CODPRODDNF | NUMBER(22,3) | Código produto (DNF) | OPERACIONAL | — |
| CAPVOLDNF | NUMBER(22,5) | capacidade Volume (DNF) | OPERACIONAL | — |
| FATORCONVDNF | NUMBER(22,18) | Fator de conversão (DNF) | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código da situação tributária. | OPERACIONAL | — |
| CODICM | NUMBER(8,4) | %ICMSCMV. | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | %ICMS Antecipado. | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | % base de redução. | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | % Desconto Custo. | OPERACIONAL | — |
| IVATAB | NUMBER(8,4) | % IVA. | OPERACIONAL | — |
| ALIQICMS1TAB | NUMBER(8,4) | % Aliq. Interna. | OPERACIONAL | — |
| ALIQICMS2TAB | NUMBER(8,4) | % Aliq. Externa. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(2) | Situação Tributária. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
