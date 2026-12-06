# 📊 Tabela: PCLOGPCPARAMFILIALTRANSF

### Estrutura de Colunas e Restrições

                  Tabela              Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPCPARAMFILIALTRANSF             DTALTER          DATE                      Data da Alteração            OPERACIONAL                        —
PCLOGPCPARAMFILIALTRANSF             CODFUNC   NUMBER(8,0)                  Código do Funcionário            OPERACIONAL                        —
PCLOGPCPARAMFILIALTRANSF        CONFIGURACAO VARCHAR2(100)                   Nome da Configuração            OPERACIONAL                        —
PCLOGPCPARAMFILIALTRANSF  CODIGOFILIALORIGEM   VARCHAR2(2)  Código da Filial Origem Transferência            OPERACIONAL                        —
PCLOGPCPARAMFILIALTRANSF CODIGOFILIALDESTINO   VARCHAR2(2) Código da Filial Destino Transferência            OPERACIONAL                        —
PCLOGPCPARAMFILIALTRANSF          VALORATUAL VARCHAR2(100)                            Valor Atual            OPERACIONAL                        —
PCLOGPCPARAMFILIALTRANSF         VALORANTIGO VARCHAR2(100)                           Valor Antigo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*