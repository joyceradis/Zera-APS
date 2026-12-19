# Governança técnica e clínica

Registro de arquitetura e operação pública do Zera APS. Revisão inicial: 18/12/2026. Não é autorização de implantação, contratação, uso assistencial ou comercialização.

## Fronteiras e fontes de verdade

| Domínio | Registro autorizado | Restrição |
|---|---|---|
| Produto público | README, interface estática, roadmap e issues | Consulta documental, não prontuário; nenhuma função não demonstrada |
| Critérios PEC C1–C7 | data/regras-aps-2026.json e revisões documentais | Somente regras existentes e verificadas; data/regras.js é gerado, não é outra fonte de verdade |
| Planejamento regulatório | data/planejamento-aps-2027.json e PLANEJAMENTO-APS-2027.md | Peso oficial e cobertura nominal, não apuração, triagem clínica ou promessa financeira |
| Vigilância normativa | data/fontes-monitoradas.json, relatório de execução e revisão humana | Disponibilidade/hash não comprovam vigência; sem reescrever regras ou baselines automaticamente |
| Indicadores agregados, PAS, contratos e financiamento municipal | AuditorES (repositório independente) | Referências cruzadas públicas apenas; não importar código, dados ou lógica de gestão para Zera APS |
| Pesquisa proprietária, decisões comerciais, protótipos não divulgados | Ambiente separado e privado, autorizado pela titular | Nunca em branches, PRs, issues, discussions, código servido ao cliente ou artefatos públicos |
| Dados identificáveis de pacientes, credenciais e segredos | Não pertencem a este repositório, inclusive em branches ou ambientes privados de desenvolvimento | Proibidos em fixtures, screenshots, logs, anexos, histórico, automações e prompts de trabalho |

O repositório é público, incluindo histórico e branches. Não confundir branch de desenvolvimento com confidencialidade. As dependências do site publicado devem permanecer estáveis. Não copiar código entre os projetos; avaliar direitos e compatibilidade da licença antes de qualquer reutilização. Não mudar licença, visibilidade, hosting, permissões, orçamento ou acesso a sistemas sem autorização específica. Para política de relato de incidentes, ver [SECURITY.md](../SECURITY.md). Uma ideia não publicada deve permanecer fora daqui.

## Estados e gates de qualidade

1. **Hipótese / lacuna:** estudo a fazer, sem regra nova nem alegação de funcionamento.
2. **Documentado:** fonte oficial, versão/data, seção, exceções; no caso clínico, cruzamento com guia PEC e responsáveis. A base v0.3.0 está neste estado; não confundir com versão pública da interface v0.9.1.
3. **Verificação de software:** testes sintéticos, integridade, acessibilidade/ergonomia, revisão de segurança proporcional ao escopo. CI verde só comprova os checks executados.
4. **Validação local autorizada:** conferir instalação e caminhos reais sem copiar registros identificáveis; aprovação da equipe responsável e registro da modalidade de equipe, versão e limitações.
5. **Homologação humana:** decisão explícita da responsabilidade clínica e institucional; nunca efetuada por bot, workflow ou aprovação técnica de PR. Depois disso, implantação e eventual piloto requerem decisão própria.

P0 continua aberto: [#6](https://github.com/joyceradis/Zera-APS/issues/6) (ergonomia e métricas) e [#7](https://github.com/joyceradis/Zera-APS/issues/7) (homologação clínica). O [PR #16](https://github.com/joyceradis/Zera-APS/pull/16) consolidou somente planejamento. Não liberar C2, C1 ou C6, piloto, integração, credenciais ou comercialização com base apenas nos testes de CI. O peso de um indicador jamais define prioridade clínica.

## Organização do trabalho

- [Roadmap](ROADMAP.md): dependências e critérios de saída. Issues são a fonte de verdade de tarefas e progresso. [#17](https://github.com/joyceradis/Zera-APS/issues/17) é a triagem e discussão técnica pública; [#2](https://github.com/joyceradis/Zera-APS/issues/2) é o épico histórico, não a fila de execução atual.
- [Decisões](DECISOES.md): motivo, alternativa, impacto, evidência, limite. Não documentar pesquisas reservadas em público.
- Um trabalho = issue/decisão relacionada, branch a partir da main, escopo pequeno e PR. Antes do commit, revisar diff, classificações de informação, fonte, impacto e teste. Revisão independente de software não substitui aprovação clínica. Links de PR, commits e runs conservam a evidência.
- Gate de promoção técnica: checks previstos aprovados, conflitos resolvidos e revisão explícita; alteração normativa/assistencial exige revisão humana e evidência de validação apropriada. Falha ou ausência de prova impede promoção. Nenhuma automação faz auto-merge, marca homologação ou modifica a regra canônica.
- Rollback: reverter o PR via novo commit/PR, preservar histórico e identificar a versão afetada. Não reescrever histórico, excluir branches ou tentar apagar exposição pública sem plano aprovado; uma cópia pública anterior pode persistir.

## Automação e custo

| Controle | Gatilho | Resultado |
|---|---|---|
| Integridade e contraste | PR, push main e manual | JSON/JS, links, pesos/cobertura, sintaxe e testes offline de governança/vigia |
| Interface | PR, push nas branches de trabalho previstas e manual | Playwright 1.56 e Chromium, casos sintéticos; imagens de falha por prazo curto |
| Vigia normativa | Segunda-feira, 09h17 Brasília (12h17 UTC), e manual, apenas após entrada na branch padrão | Sumário de disponibilidade e hashes de fontes oficiais; divergência, indisponibilidade ou verificação incompleta sinalizam investigação |
| Revisão humana | Antes de release, por alerta e no início de quadrimestre | Confirmar vigência, consolidação, revogações e método; abrir tarefa sanitizada quando necessário |

Usar runner padrão do GitHub em repositório público, permissões de leitura, timeout e cancelamento de duplicatas. Não adicionar API paga, runner premium, serviço externo, infraestrutura persistente, cobrança, segredos ou autenticação. Ver [regras de cobrança do Actions](https://docs.github.com/en/actions/concepts/billing-and-usage); se o plano ou visibilidade mudar, revisar custo antes de executar. A agenda não garante horário exato (pode atrasar, e o GitHub pode desativar schedules por inatividade). O vigia não é busca exaustiva de novas normas e não confirma validade legal; investigar fontes novas em revisão humana. A configuração não altera o deploy existente nem autoriza uso comercial do Pages; ver [limites do Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).

## Proteção de informação e autoria

Preservar histórico de commits, evidências documentais e identificação de autoria. Não há garantia contra visualização, fork ou cópia de material público; ver [GitHub — licenciamento](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository). Nenhuma licença nova foi concedida por este documento; eventual licença, registro ou contrato depende de avaliação e decisão da titular. Não prometer proteção absoluta de ideias, normas públicas ou arquivos já publicados.
