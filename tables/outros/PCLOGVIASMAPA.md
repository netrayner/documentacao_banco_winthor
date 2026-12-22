# 📊 Tabela: PCLOGVIASMAPA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de emissão do mapa | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Numero de carregamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Nº trans. nf. Simples remessa | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Cód. Func. Emissor do mapa | OPERACIONAL | — |
| MAQUINA | VARCHAR2(30) | Maquina de onde foi emitido o mapa | OPERACIONAL | — |
| USUARIO | VARCHAR2(50) | Nome do funcionario emissor mapa | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(20) | Programa gerador do registro | OPERACIONAL | — |
| NUMVIASMAPA | NUMBER(2,0) | Numero de vias da emissao mapa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
