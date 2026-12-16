# 📊 Tabela: PCAGENDAPEDIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Numero pedido de compra | OPERACIONAL | — |
| NUMPED1 | NUMBER(10,0) | Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes. | OPERACIONAL | — |
| NUMPED2 | NUMBER(10,0) | Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes. | OPERACIONAL | — |
| NUMPED3 | NUMBER(10,0) | Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes. | OPERACIONAL | — |
| NUMPED4 | NUMBER(10,0) | Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes. | OPERACIONAL | — |
| DTAGENDA | DATE | Data do agendamento | CHAVE PRIMÁRIA (PK) | — |
| HORAAGENDA | VARCHAR2(5) | Hora do agendamento | CHAVE PRIMÁRIA (PK) | — |
| HORACHEGADA | VARCHAR2(5) | Hora que o caminhão chegou | OPERACIONAL | — |
| TIPOCARGA | NUMBER(1,0) | Paletizada ou estivada | OPERACIONAL | — |
| CARACTERISTICA | NUMBER(1,0) | Seco, Resfriado, Congelado, Perigoso | OPERACIONAL | — |
| PESO | NUMBER(10,3) | Peso da carga de todos os pedidos no caminhão. Igual rotina 209 | OPERACIONAL | — |
| VOLUME | NUMBER(10,3) | Volume da carga de todos os pedidos no caminhão. Igual rotina 209 | OPERACIONAL | — |
| QTCAIXAS | NUMBER(10,2) | Quantidade de caixas que vieram no caminhão | OPERACIONAL | — |
| TEMPODESCARGA | VARCHAR2(5) | Tempo que demorou para descarregar | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(1) | CIF ou FOB | OPERACIONAL | — |
| BOX | NUMBER(2,0) | Numero do box onde o caminhão será descarregado. Vai de 0 a 9 | CHAVE PRIMÁRIA (PK) | — |
| OBS | VARCHAR2(200) | Campo observação para anotar algum detalhe da carga | OPERACIONAL | — |
| SENHA | VARCHAR2(20) | Campo contém a senha informada ao caminhoneiro. Sua geração é automatica | OPERACIONAL | — |
| TEMPODESCARGAPREVISTO | VARCHAR2(5) | Previsão de tempo do descarregamento | OPERACIONAL | — |
| HORASAIDA | VARCHAR2(5) | Hora que o caminhão esta saindo | OPERACIONAL | — |
| HORALIBERACAONF | VARCHAR2(5) | Hora que a nota fiscal caminhoneiro foi liberada pela expedição | OPERACIONAL | — |
| AGENDAMENTO | VARCHAR2(1) | Campo para informar se é um agendamento ou não | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
