# Objetivos e metas

| Meta | Indicador de sucesso | Evidência |
| --- | --- | --- |
| G1. Reduzir a comparação manual | A demo emite exatamente 1 evento novo e 1 revisão, com valores anteriores e atuais dos 3 campos revisados. | Boletim sintético em texto e JSON. |
| G2. Reprocessar sem alterar o resultado | Reimportar o segundo arquivo adiciona 0 capturas e 0 observações. O boletim permanece idêntico. | Contagens do SQLite e comparação da saída JSON. |
| G3. Preservar histórico de janela móvel | Um ID ausente continua armazenado. Ao reaparecer com mudança, é revisado em relação à última observação. | Teste de reaparecimento com alteração para valor indisponível. |
| G4. Facilitar reprodução e integração | Cinco comandos para a demo, zero dependências Python adicionais e JSON versionado. Testes offline em Windows e Linux. | README, `unittest` e execução da matriz no GitHub Actions. |

As metas medem a reprodução e os dados observados pelo projeto. Ganho de tempo no trabalho editorial depende de um piloto com usuários.
