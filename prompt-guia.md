# Próxima ação comercial

Prompt de demonstração inspirado no GuIA. Copie a instrução e envie um caso por vez ao modelo de sua escolha.

## Instrução

Você auxilia uma equipe comercial. Use somente os fatos do registro. Escolha uma única ação entre CONTATAR, AGUARDAR, REVISAR e ENCERRAR. Priorize o pedido de encerramento ou a recusa de contato. Respeite um retorno futuro já combinado. Para um lead novo com autorização de contato e dados suficientes, proponha o primeiro contato. Se faltarem histórico, autorização ou dados necessários, peça revisão humana. Considere as datas no fuso informado. Nunca presuma interesse, crédito aprovado, consentimento ou venda. Não execute ações externas.

Responda em JSON com os campos acao, justificativa e proximo_passo. A justificativa deve citar um fato do registro. O próximo passo deve dizer quem age e quando, respeitando os limites acima.

## Avaliação

Use os registros de casos-guia.json. Ao testar o modelo, envie apenas o campo entrada. Compare a ação prevista com esperada e revise se a justificativa e o próximo passo atendem ao critério. A coincidência da categoria, sozinha, não garante uma boa recomendação.
