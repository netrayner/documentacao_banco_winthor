# 📊 Tabela: PCOFERTAPROGRAMADAI

> **Descrição (Oracle):** Tabela de Cadastro de Ofertas Programadas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| CODOFERTA | NUMBER(6,0) | Código da Oferta. | CHAVE PRIMÁRIA (PK) | — |
| CODITEM | NUMBER(6,0) | Código do Item. | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(16,0) | Código da Embalagem. | OPERACIONAL | — |
| VLOFERTA | NUMBER(18,6) | Valor da oferta. | OPERACIONAL | — |
| MOTIVOOFERTA | VARCHAR2(60) | Motivo da oferta | OPERACIONAL | — |
| DTEMISSAOETIQ | DATE | Data da emissão de etiqueta da oferta. | OPERACIONAL | — |
| QTMAXVENDA | NUMBER(10,3) | Quantidade máxima do item em oferta para cada cupom fiscal | OPERACIONAL | — |
| CODOFERTAORIG | NUMBER(6,0) | Códito da oferta a qual o item obteve o preço | OPERACIONAL | — |
| QTMAXOFERTA | NUMBER(22,8) | Quantidade Máxima do produto em oferta. | OPERACIONAL | — |
| QTVENDAOFERTA | NUMBER(22,8) | Quantidade de produto vendidos na oferta | OPERACIONAL | — |
| VLOFERTAATAC | NUMBER(18,6) | Valor oferta Atacado | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do rpdouto | OPERACIONAL | — |
| RECOMPOSICAO | VARCHAR2(1) | Porduto é de recomposição | OPERACIONAL | — |
| MOTIVO | VARCHAR2(500) | Observação do motivo da recomposição | OPERACIONAL | — |
| DATAEXCLUSAO | DATE | Define a data que o item foi excluído devido a alteração do seu preço | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
