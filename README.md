<p align="center">
  <img src="assets/logo.png" alt="Stackin: emissão de nota fiscal eletrônica pelo chat" width="120">
</p>

<h1 align="center">Sua nota fiscal. Até pelo chat.</h1>

<p align="center">
  Emita, consulte, corrija e cancele NF-e e NFS-e dentro do Claude, ChatGPT ou Gemini.
  A Stackin confere os dados e só emite depois do seu sim.
</p>

<p align="center">
  Plugin MCP (Model Context Protocol) da Stackin para emitir nota fiscal eletrônica pelo chat,
  também no Codex, no Cursor e em qualquer cliente MCP.
</p>

<p align="center">
  <a href="https://github.com/stackin-io/stackin-mcp-plugin/blob/master/LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/license-MIT-2cb556.svg?style=flat"></a>
  <a href="https://mcp.stackin.io/mcp"><img alt="Servidor MCP" src="https://img.shields.io/badge/MCP-streamable--http-1f7a4d"></a>
  <a href="https://docs.stackin.io/mcp"><img alt="Documentação" src="https://img.shields.io/badge/docs-docs.stackin.io-informational"></a>
  <a href="https://app.stackin.io"><img alt="Obter uma chave de API" src="https://img.shields.io/badge/API%20key-app.stackin.io-black"></a>
</p>

---

## Emita notas sem sair da conversa

Peça em português, do jeito que você falaria com uma pessoa do financeiro: *"emita uma NFS-e de
R$ 1.500,00 de consultoria para a Empresa Exemplo Ltda"*. A Stackin confere os dados, mostra o
resumo e só emite depois do seu sim.

- **Quem emite nota** (NF-e de produtos, NFS-e de serviços): emita, consulte, baixe o PDF e o XML e cancele sem sair da conversa.
- **Escritórios de contabilidade**: uma conexão pode cobrir várias empresas, cada uma com as suas permissões. Você escolhe a empresa em cada pedido.
- **Rejeição da SEFAZ**: a Stackin lê o código de rejeição, explica em palavras simples qual campo está errado e indica se o caminho é reemitir ou corrigir com carta de correção.
- **Notas recebidas**: veja o que outras empresas emitiram contra o seu CNPJ e faça a manifestação do destinatário.
- **Clientes e itens**: cadastre uma vez, emita pelo cadastro nos meses seguintes.

Comece em homologação, sem valor fiscal, e passe para produção quando estiver tranquilo. O
certificado digital é enviado uma vez em [app.stackin.io](https://app.stackin.io) e fica no
servidor da Stackin. Você pode conectar por login (OAuth) ou por chave de API.

Para conectar, vá direto para [Instalação](#instalação). Dúvidas: [docs.stackin.io](https://docs.stackin.io).

## O que é

A Stackin é uma API fiscal brasileira que você usa pelo chat: um servidor MCP hospedado com cinquenta e duas ferramentas e dezessete skills para
documentos fiscais brasileiros. O modelo conversa com a Stackin, e a Stackin conversa com a
SEFAZ e com os webservices municipais de NFS-e. Não há SDK para instalar, XML para assinar nem
certificado no cliente.

## Para quem é

- **Empresas que emitem NF-e ou NFS-e** e querem emitir pedindo, com uma confirmação antes de qualquer emissão.
- **Escritórios de contabilidade** que atendem várias empresas e precisam de uma conexão só para alcançar todas.
- **Desenvolvedores e integradores** que querem um agente lendo, emitindo e conciliando notas por um protocolo padrão.

## O que você pode fazer

**Emitir**
- NF-e (produtos) e NFS-e (serviços), conferindo antes se a empresa está pronta e validando o payload antes de enviar.
- Emitir para um cliente salvo e a partir do catálogo de itens, de modo que descrição, preço e códigos fiscais já vêm preenchidos.
- Primeira nota pela conversa: ver o que bloqueia a empresa, completar o endereço pelo cadastro, testar em homologação e só então ir para produção.

**Consultar**
- Encontrar um documento, ler o status, baixar o PDF (DANFE / DANFSe) e o XML autorizado.
- Resolver uma NFS-e de resultado desconhecido pelo id da DPS.
- Estatísticas: quantos documentos, quanto foi faturado, se as rejeições estão subindo.

**Diagnosticar uma rejeição**
- Ler o código de rejeição da própria autoridade fiscal, ter a explicação em palavras simples com o campo errado e escolher entre reemitir e corrigir.

**Cancelar e corrigir**
- Cancelar com confirmação antes do passo irreversível.
- Enviar uma carta de correção (CC-e) contra uma NF-e autorizada e inutilizar uma faixa de numeração de NF-e não usada. As duas valem só para NF-e.

**Notas recebidas**
- Listar as NF-e que outras empresas emitiram contra a sua, ler o detalhe e o XML completo e fazer a manifestação.

**Clientes e itens**
- Buscar, salvar, corrigir, desativar e reativar clientes e itens do catálogo.

**Webhooks**
- Cadastrar, alterar e remover endpoints e ver se as entregas chegam.

**Consulta fiscal**
- Resolver um NCM, CFOP ou CEST em vez de adivinhar, obter candidatos de NBS para um código de serviço, simular IBS/CBS e confirmar de quem é um CNPJ. A sugestão de um código é mostrada a você e só é usada depois da sua confirmação.

**Conta**
- Ler o plano, o uso, o extrato de créditos, as notificações e a loja Nuvemshop conectada (somente leitura). A compra de créditos continua no painel.

## Veja funcionando

O mesmo pedido em três clientes: o modelo lê a última nota, mostra os dados, espera o sim e só
então emite.

<p align="center">
  <img src="assets/screens/claude.svg" width="900" alt="Mock de conversa no Claude: o usuário pede uma nova nota como a última, a Stackin lista as notas, mostra um cartão com os dados (NFS-e, Empresa Exemplo Ltda, R$ 5.000,00) e, depois do sim do usuário, emite e oferece o PDF da DANFSe">
  <br><sub>Claude (mock ilustrativo). Os dados são inventados.</sub>
</p>

<p align="center">
  <img src="assets/screens/chatgpt.svg" width="900" alt="Mock de conversa no ChatGPT: o mesmo fluxo de NFS-e com a Stackin, cartão de confirmação, status de emitida e o PDF da DANFSe">
  <br><sub>ChatGPT (mock ilustrativo). Os dados são inventados.</sub>
</p>

<p align="center">
  <img src="assets/screens/gemini.svg" width="900" alt="Mock de conversa no Gemini: o mesmo fluxo de NFS-e com a Stackin, cartão de confirmação, status de emitida e o PDF da DANFSe">
  <br><sub>Gemini (mock ilustrativo). Os dados são inventados.</sub>
</p>

<details>
<summary>Versão em texto da conversa</summary>

```text
Você:     Emita uma nova nota com os mesmos dados da última que deu certo

Stackin:  [list_invoices] Vou preparar a NFS-e com os mesmos dados da última
          nota. Confirma os detalhes abaixo?

            Tipo         NFS-e
            Cliente      Empresa Exemplo Ltda
            CNPJ         00.000.000/0001-00
            Serviço      Desenvolvimento de software
            Valor        R$ 5.000,00
            Ambiente     Produção

Você:     Sim, pode emitir

Stackin:  [issue_invoice] A nota foi emitida.
          NFS-e emitida: a autoridade fiscal autorizou o documento.
          DANFSe-000081.pdf
```

</details>

Ir para: [Instalação](#instalação) · [Autenticação](#autenticação-oauth-ou-chave-de-api) · [Skills](#skills) · [Estrutura do repositório](#o-que-há-neste-repositório) · [FAQ](#faq)

## Instalação

| Propriedade | Valor |
|---|---|
| Endpoint | `https://mcp.stackin.io/mcp` |
| Transporte | `streamable-http` |
| Autenticação | OAuth 2.1 com PKCE e registro dinâmico de cliente, ou chave Bearer estática |
| Ambientes | Homologação e produção, fixados na chave ou na conexão autorizada |

Todos os trechos abaixo usam a mesma URL. Onde um trecho envia um cabeçalho, a chave vem de uma
variável de ambiente chamada `STACKIN_API_KEY`; sem o cabeçalho, um cliente que fala OAuth do MCP
faz o login para você (veja [Autenticação](#autenticação-oauth-ou-chave-de-api)). Cada cliente
escreve a interpolação de variáveis do seu jeito, então copie o trecho do seu.

- [Claude Code](#claude-code)
- [Claude.ai e Claude Desktop](#claudeai-e-claude-desktop)
- [ChatGPT](#chatgpt)
- [Codex](#codex)
- [Cursor](#cursor)
- [VS Code](#vs-code)
- [Windsurf](#windsurf)
- [Zed](#zed)
- [Gemini CLI](#gemini-cli)
- [Goose](#goose)
- [Por API: xAI, OpenAI, Anthropic](#por-api-xai-openai-anthropic)
- [Clientes locais: Open WebUI, LM Studio, LibreChat, AnythingLLM, Jan](#clientes-locais)
- [Qualquer cliente só stdio: mcp-remote](#qualquer-cliente-só-stdio-mcp-remote)

### Claude Code

O repositório é o seu próprio marketplace, então o plugin instala direto do GitHub:

```bash
claude plugin marketplace add stackin-io/stackin-mcp-plugin
claude plugin install stackin@stackin
```

O plugin traz as dezessete skills e aponta o Claude Code para `https://mcp.stackin.io/mcp`.
**Não há nada para configurar**: a primeira chamada de ferramenta responde 401 com
`WWW-Authenticate` e o Claude Code segue o fluxo. Rode `/mcp` na sessão, autorize no navegador
que abrir e o token fica guardado para você.

Prefere uma chave estática? Adicione o servidor à mão em vez de instalar o plugin (sem as skills):

```bash
claude mcp add --transport http stackin https://mcp.stackin.io/mcp \
  --header "Authorization: Bearer ${STACKIN_API_KEY}"
```

### Claude.ai e Claude Desktop

**Customize → Connectors → + Add → Add custom connector**. Nome `Stackin`, URL
`https://mcp.stackin.io/mcp`, e entre quando for pedido: o conector se registra sozinho, então os
campos de cliente OAuth ficam vazios. Em Team e Enterprise, um Owner adiciona em **Organization
settings → Connectors**. Um conector adicionado no claude.ai também fica disponível no Claude
Desktop.

### ChatGPT

O plugin da Stackin foi enviado ao diretório do ChatGPT e está em revisão pela OpenAI, ainda não
publicado. Enquanto isso, adicione como conector MCP personalizado, no modo desenvolvedor: **chatgpt.com → Plugins → + → Add custom MCP server**, Server URL
`https://mcp.stackin.io/mcp`, autenticação **OAuth**, depois crie como plugin e instale. O
ChatGPT não tem opção de cabeçalho personalizado, então o OAuth é o único caminho. O passo a
passo, com vídeo, está em [docs.stackin.io/mcp](https://docs.stackin.io/mcp).

Para submeter o plugin à OpenAI, gere o pacote e envie em
[platform.openai.com/plugins](https://platform.openai.com/plugins):

```bash
python3 scripts/build_chatgpt_zip.py
```

O ZIP fica em `dist/stackin-chatgpt-plugin.zip` (ou no caminho que você passar). Ele leva o
manifesto, o `.mcp.json`, os assets e as skills, e não leva o `.app.json`, que a OpenAI recusa.
O `scripts/check_manifests.py` gera e valida o pacote em todo pull request.

O console da OpenAI aceita apenas esta forma, definida em `scripts/chatgpt_zip.json`:

- o `name` do manifesto é o id do plugin que a OpenAI já criou (`app-…`), e não `stackin`;
- sem a chave `apps`;
- o `.mcp.json` só leva a URL do servidor, sem o bloco de OAuth: o console reaproveita a
  conexão que já existe;
- `extensions.com.openai.review.test_cases` com 5 casos positivos (`description`, `prompt`,
  `tools_triggered` como texto, `expected_behavior`) e 3 negativos (`description`, `prompt`).

A versão vem do `LAST_VERSION` e os horários dentro do ZIP são fixos, então o mesmo
commit gera sempre o mesmo arquivo.

### Codex

```bash
codex mcp add stackin --url https://mcp.stackin.io/mcp
```

O Codex faz o login OAuth quando o servidor pedir. Com uma chave de API, em
`~/.codex/config.toml`:

```toml
[mcp_servers.stackin]
url = "https://mcp.stackin.io/mcp"
bearer_token_env_var = "STACKIN_API_KEY"
```

O plugin (`.codex-plugin/` + `.app.json`) também instala no Codex a partir de
`.agents/plugins/marketplace.json`, com as skills.

### Cursor

Link de instalação (o GitHub não renderiza links de esquema personalizado como clicáveis, então
cole no navegador ou ponha atrás de um botão na sua própria página):

```
cursor://anysphere.cursor-deeplink/mcp/install?name=stackin&config=eyJ1cmwiOiJodHRwczovL21jcC5zdGFja2luLmlvL21jcCJ9
```

`config` é o base64 de `{"url":"https://mcp.stackin.io/mcp"}`. À mão, em `.cursor/mcp.json`
(projeto) ou `~/.cursor/mcp.json` (global): o Cursor quer `${env:VAR}`:

```json
{
  "mcpServers": {
    "stackin": {
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer ${env:STACKIN_API_KEY}" }
    }
  }
}
```

O repositório também é um plugin do Cursor (`.cursor-plugin/plugin.json`), com as skills.

### VS Code

Link de instalação (Insiders: troque `vscode:` por `vscode-insiders:`):

```
vscode:mcp/install?%7B%22name%22%3A%22stackin%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.stackin.io%2Fmcp%22%7D
```

Pelo terminal:

```bash
code --add-mcp '{"name":"stackin","type":"http","url":"https://mcp.stackin.io/mcp"}'
```

Com uma chave de API, em `.vscode/mcp.json`: o VS Code pergunta a chave e a mantém fora do arquivo:

```json
{
  "inputs": [
    { "type": "promptString", "id": "stackin-key", "description": "Stackin API key", "password": true }
  ],
  "servers": {
    "stackin": {
      "type": "http",
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer ${input:stackin-key}" }
    }
  }
}
```

### Windsurf

No `mcp_config.json` do Windsurf (abra em **Cascade → MCP servers → View raw config**). A chave
é `serverUrl`, não `url`:

```json
{
  "mcpServers": {
    "stackin": {
      "serverUrl": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer ${env:STACKIN_API_KEY}" }
    }
  }
}
```

### Zed

No `settings.json`. Sem `headers`, o Zed faz o fluxo OAuth:

```json
{
  "context_servers": {
    "stackin": {
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer <your API key>" }
    }
  }
}
```

### Gemini CLI

O repositório é uma extensão do Gemini CLI (`gemini-extension.json`), com as skills:

```bash
gemini extensions install https://github.com/stackin-io/stackin-mcp-plugin
```

Ou só o servidor:

```bash
gemini mcp add --transport http stackin https://mcp.stackin.io/mcp
```

No `settings.json`, `httpUrl` é HTTP streamable (`url` significaria SSE):

```json
{
  "mcpServers": {
    "stackin": {
      "httpUrl": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer $STACKIN_API_KEY" }
    }
  }
}
```

### Goose

Link de instalação:

```
goose://extension?url=https%3A%2F%2Fmcp.stackin.io%2Fmcp&type=streamable_http&id=stackin&name=Stackin&description=Brazilian%20fiscal%20documents%20%28NF-e%20and%20NFS-e%29
```

Ou `goose configure` → **Add Extension** → **Remote Extension (Streamable HTTP)** → URL
`https://mcp.stackin.io/mcp`.

### Por API: xAI, OpenAI, Anthropic

Essas APIs chamam um servidor MCP remoto em seu nome; envie a chave como token Bearer.

**xAI** (`POST https://api.x.ai/v1/responses`), em `tools`:

```json
{
  "type": "mcp",
  "server_label": "stackin",
  "server_url": "https://mcp.stackin.io/mcp",
  "authorization": "<your API key>"
}
```

**OpenAI Responses API**, em `tools` (`authorization` não é guardada; envie a cada requisição):

```json
{
  "type": "mcp",
  "server_label": "stackin",
  "server_url": "https://mcp.stackin.io/mcp",
  "authorization": "<your API key>",
  "require_approval": "always"
}
```

**Anthropic Messages API** (conector MCP), com o cabeçalho
`anthropic-beta: mcp-client-2025-11-20`:

```json
{
  "mcp_servers": [
    {
      "type": "url",
      "url": "https://mcp.stackin.io/mcp",
      "name": "stackin",
      "authorization_token": "<your API key>"
    }
  ],
  "tools": [{ "type": "mcp_toolset", "mcp_server_name": "stackin" }]
}
```

Emitir é irreversível e tem efeito legal: mantenha uma aprovação humana na frente de
`issue_invoice` e `cancel_invoice` quando uma API conduz as chamadas.

### Clientes locais

**Open WebUI** (0.6.31 ou superior): **Admin Settings → Integrations → External Tool Servers →
+ Add Connection**, tipo **MCP (Streamable HTTP)**, URL `https://mcp.stackin.io/mcp`, auth
**Bearer** com a sua chave.

**LM Studio**, em `mcp.json`:

```json
{
  "mcpServers": {
    "stackin": {
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer <your API key>" }
    }
  }
}
```

**LibreChat**, em `librechat.yaml`: `{{STACKIN_API_KEY}}` é pedida a cada usuário:

```yaml
mcpServers:
  stackin:
    type: streamable-http
    url: https://mcp.stackin.io/mcp
    headers:
      Authorization: "Bearer {{STACKIN_API_KEY}}"
    customUserVars:
      STACKIN_API_KEY:
        title: Stackin API key
        description: Generate one at app.stackin.io
        sensitive: true
```

**AnythingLLM**, em `<storage>/plugins/anythingllm_mcp_servers.json`. O `type` é obrigatório:
sem ele o AnythingLLM assume SSE.

```json
{
  "mcpServers": {
    "stackin": {
      "type": "streamable",
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer <your API key>" }
    }
  }
}
```

**Jan** documenta apenas servidores locais (por comando): use a ponte `mcp-remote` abaixo como
comando.

### Qualquer cliente só stdio: mcp-remote

Um cliente que só abre servidores locais alcança o hospedado por meio do
[`mcp-remote`](https://github.com/geelen/mcp-remote). Mantenha o argumento do cabeçalho sem
espaços, porque alguns clientes dividem os argumentos neles, e ponha o espaço dentro da variável:

```json
{
  "mcpServers": {
    "stackin": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.stackin.io/mcp", "--header", "Authorization:${AUTH}"],
      "env": { "AUTH": "Bearer <your API key>" }
    }
  }
}
```

Sem `--header`, o `mcp-remote` faz o fluxo OAuth sozinho em um navegador.

## Autenticação: OAuth ou chave de API

Dois caminhos, e eles se comportam de forma diferente.

**Uma chave de API.** Gere uma em [app.stackin.io](https://app.stackin.io); ela já carrega o
ambiente, então não há nada para escolher no cliente. Envie como
`Authorization: Bearer <key>`.

**OAuth, sem chave nenhuma.** Deixe o cabeçalho de fora: uma chamada de ferramenta responde 401
com `WWW-Authenticate` apontando para `/.well-known/oauth-protected-resource`, que é o que faz o
Claude Code oferecer o login quando você roda `/mcp`. O servidor aceita registro dinâmico de
cliente (`/oauth/register`), então um cliente que se registra sozinho recebe um `client_id` sem
que ninguém precise responder nada. O Cursor também pode guardar credenciais de cliente estáticas
sob uma chave `auth` em vez de se registrar dinamicamente.

**O que uma conexão pede para permitir.** A tela de consentimento lista os escopos. Quatro deles
cobrem a conta e a loja: `account:read`, `billing:read`, `notifications` e `integration:read`.
`get_account`, `get_billing` e `notifications` leem uma pessoa, não uma empresa, então exigem a
conexão OAuth: uma chave de API é recusada com `user_required`. `get_integrations` exige
`integration:read`. Uma conexão feita antes desses escopos existirem é convidada a reconectar na
primeira vez que uma dessas ferramentas for usada.

O fluxo no navegador foi concluído a partir do ChatGPT e do Claude Code (o `.mcp.json` do plugin
não leva cabeçalho, então toda chamada que ele faz roda com um token OAuth). Se um cliente parar
no meio, olhe o `redirect_uri` que ele usa: o `/oauth/authorize` só aceita uma URI que o cliente
registrou.

## Skills

Uma skill só existe onde a ordem das operações, ou uma regra fiscal, acrescenta algo que a
descrição de uma ferramenta não carrega sozinha.

| Skill | O que carrega |
|---|---|
| `issue-invoice` | Qual documento a situação pede, conferir se a empresa está pronta, buscar o destinatário no cadastro de clientes e cada linha no catálogo, e validar antes de emitir |
| `first-invoice` | De "não pronta" ao primeiro documento real: prontidão uma vez, completar a empresa com `update_company`, ler o perfil de NFS-e, os contadores de documentos, as tabelas de referência e um CEP primeiro, um teste em homologação e depois produção |
| `consult-invoice` | Encontrar um documento, qual identificador cada operação recebe, resolver uma NFS-e `OUTCOME_UNKNOWN` pelo id da DPS, ler o XML autorizado com `get_invoice_xml` e contar com `invoice_stats` |
| `cancel-invoice` | Confirmar antes de um ato irreversível e quando uma carta de correção é a ferramenta certa |
| `diagnose-invoice` | Ler o código de rejeição da própria autoridade fiscal, `explain_rejection`, e escolher entre reemitir e corrigir |
| `correct-invoice` | Enviar uma carta de correção contra uma NF-e autorizada e o que uma CC-e não pode alterar |
| `invalidate-numbering` | Conferir o que já foi declarado e depois inutilizar uma faixa de NF-e reservada e nunca usada |
| `received-invoices` | Ler documentos que outras empresas emitiram contra esta, baixar o XML completo, ler estatísticas, detalhe e PDF com `get_received_invoice` e responder a eles |
| `fiscal-lookup` | Resolver um NCM, CFOP ou CEST antes de emitir, tratar uma sugestão de `classify_item` como sugestão e simular IBS/CBS com `calculate_ibs_cbs` |
| `taxpayer-lookup` | Confirmar de quem é um CNPJ e por que um 404 não significa CNPJ inválido |
| `manage-clients` | Buscar, salvar e corrigir os clientes salvos da empresa e por que um duplicado é recusado |
| `manage-items` | Buscar, salvar e corrigir o catálogo de produtos e serviços da empresa e emitir a partir dele com `item_id` |
| `select-company` | Escolher para qual empresa uma chamada age quando uma conexão cobre várias e ver os apps conectados a ela |
| `account-billing` | Ler o perfil da pessoa, o plano e o uso da conta, o extrato de créditos e os pacotes à venda; nunca comprar créditos nem mudar de plano |
| `notifications` | Ler a caixa de entrada, não lidas primeiro, e marcar como lida só quando pedido |
| `integrations` | Ler os pedidos da loja Nuvemshop conectada por status e as suas solicitações de dados, somente leitura |
| `manage-webhooks` | Cadastrar um endpoint uma vez, nunca repetir o seu segredo, alterar os eventos no lugar com `update_webhook`, remover um e ler as suas entregas |

## O que há neste repositório

Este repositório é a **camada de distribuição**: os manifestos, as skills e os assets. O servidor
em si fica em `https://mcp.stackin.io/mcp` e fala o Model Context Protocol.

| Caminho | O que é |
|---|---|
| `.codex-plugin/plugin.json` | Identidade do plugin, versão, categoria, links legais |
| `.mcp.chatgpt.json` | O servidor MCP hospedado com OAuth, referenciado pelo `.codex-plugin/plugin.json` do repositório (o ZIP gera o próprio `.mcp.json`) |
| `.app.json` | Liga o plugin à conexão MCP registrada |
| `.agents/plugins/marketplace.json` | Marketplace local, para instalar antes de publicar |
| `plugin/.claude-plugin/plugin.json` | Identidade do plugin para o Claude Code, com o ícone ao lado |
| `.claude-plugin/marketplace.json` | Este repositório como marketplace que o Claude Code pode adicionar; a origem do plugin é `./plugin` |
| `plugin/.mcp.json` | O servidor MCP hospedado, para o Claude Code |
| `plugin/` | Tudo o que o Claude Code instala e a pasta a submeter ao diretório de plugins do Claude |
| `.cursor-plugin/plugin.json` | Identidade do plugin para o Cursor |
| `mcp.json` | O servidor MCP hospedado, no formato do Cursor |
| `gemini-extension.json` | Extensão do Gemini CLI: o servidor hospedado e o `GEMINI.md` como contexto |
| `GEMINI.md` | As skills e as regras que toda chamada segue, para o Gemini CLI |
| `server.json` | A entrada do MCP Registry |
| `plugin/skills/` | Os dezessete fluxos que precisam de mais do que a descrição de uma ferramenta (`skills/` na raiz é um link simbólico para o Gemini CLI) |
| `assets/` | Ícone e logo |
| `scripts/` | `check_skills.py` (skills contra o servidor ao vivo), `check_manifests.py` (todos os manifestos, o id do app, uma versão só, o ZIP do ChatGPT), `build_chatgpt_zip.py` e `chatgpt_zip.json` (o ZIP de submissão ao ChatGPT e sua configuração) |

## Um plugin, cinco clientes

Cada ecossistema procura no seu próprio lugar, e cada um falha em silêncio quando o arquivo falta
ou está errado:

| Cliente | Procura | O que lê |
|---|---|---|
| ChatGPT / Codex | `.codex-plugin/plugin.json` + `.app.json` | o id do app e o MCP hospedado |
| Marketplace do Codex | `.agents/plugins/marketplace.json` | este repositório como origem |
| Claude Code | `.claude-plugin/marketplace.json`, `plugin/.claude-plugin/plugin.json`, `plugin/.mcp.json` | as skills e `https://mcp.stackin.io/mcp` |
| Cursor | `.cursor-plugin/plugin.json`, `mcp.json` | as skills e o servidor, no formato do Cursor |
| Gemini CLI | `gemini-extension.json`, `GEMINI.md` | o servidor (`httpUrl`), o arquivo de contexto e `skills/` (um link simbólico para `plugin/skills/`) |

Adicionar a pasta ao Claude Code falhava com *"No marketplace manifest found …
(expected .cursor-plugin/marketplace.json or .claude-plugin/marketplace.json)"* até a linha do
Claude existir. As skills são compartilhadas: todo manifesto aponta para `plugin/skills/`, então
uma skill escrita uma vez é lida por todos os clientes. O `scripts/check_manifests.py` roda no CI
e falha com um id de app vazio, um logo que não existe ou manifestos que discordam na versão.

## MCP Registry

O `server.json` descreve o servidor hospedado para o
[MCP Registry oficial](https://registry.modelcontextprotocol.io) como uma entrada remota:
`io.github.stackin-io/stackin`, `streamable-http`, sem pacote para instalar.

A publicação é automática: empurrar uma tag `v*` roda `.github/workflows/publish-mcp.yml`, que
carimba a versão a partir da tag, autentica com **GitHub OIDC** (sem token guardado: a identidade
do próprio workflow é o que concede o namespace `io.github.stackin-io/*`) e publica.

```bash
git tag v1.0.0 && git push origin v1.0.0
```

O registry lista o repositório *público*, e é por isso que a entrada fica aqui e não junto do
código do próprio servidor.

## FAQ

**Como emitir nota fiscal pelo Claude, ChatGPT ou Gemini?** Conecte a Stackin ao cliente pelos
passos de [Instalação](#instalação) e peça em português. A Stackin mostra o resumo e só emite
depois do seu sim.

**Preciso de certificado digital (A1/A3) no cliente?** Não. O certificado é enviado uma vez em
[app.stackin.io](https://app.stackin.io) e fica no servidor.

**Funciona em produção ou só em homologação?** Os dois. O ambiente é fixado na chave de API, ou
na conexão que você autorizou por OAuth: não há nada para escolher a cada chamada.

**Quais municípios são atendidos para NFS-e?** Os que a Stackin cobre; consulte
[docs.stackin.io](https://docs.stackin.io). A NF-e é nacional, pela SEFAZ.

**Posso usar o servidor sem este plugin?** Sim, é um servidor MCP comum. O plugin só acrescenta
as skills e poupa a configuração manual.

**É grátis?** Emitir consome créditos da sua conta Stackin. Consultar e cancelar não consomem.
As NF-e recebidas estão incluídas até 50 por mês; acima disso, cada nova custa R$ 0,05 de
crédito (`get_usage` mostra em que ponto a conta está).

**As consultas de códigos respondiam 403 e agora não. O que mudou?** Até 2026-09-10 essas quatro
rotas não carregavam escopo OAuth, então um app autorizado era recusado fosse qual fosse a
permissão concedida. Agora elas exigem `invoice:read`, que toda conexão já tem: uma conexão feita
antes dessa data funciona sem ser refeita.

**Um CNPJ que sei ser válido volta 404 em `lookup_taxpayer`. Está errado?** Provavelmente não.
Esse cadastro é recarregado todo mês a partir do arquivo da Receita Federal, então uma empresa
aberta nas últimas semanas ainda não está nele. Não é uma checagem de validade, e nada deve
bloquear uma nota por causa disso.

## Notas de manutenção

**Telas do README.** `assets/screens/*.svg` e `mocks/*.html` são gerados: edite
`mocks/build_mock_svgs.py` e rode `python3 mocks/build_mock_svgs.py`. Ele confere que cada SVG
é válido, não tem script nem referência externa, fica abaixo de 60 KB e cabe na sua conversa
acima do campo de texto.

A branch `claude-plugin` é gerada a partir de `plugin/` a cada push na master e é o que o
diretório do Claude acompanha. Nunca a edite à mão. O `plugin/README.md` não pode ter imagens
nem binários dentro de `plugin/`: ele aponta para os arquivos de `assets/` pela URL absoluta da
master.

O id do app em `.app.json` foi preenchido em 2026-09-06, quando o `mcp.stackin.io` foi registrado
no Developer Mode da OpenAI e um conector real concluiu a autorização OAuth.

**O id ficou vazio de 2026-09-08 a 2026-11-20.** Remodelar `apps` de uma lista para o objeto que o
Codex lê (`{"apps": {"stackin": {"id": "asdk_app_…", "category": "…"}}}`, lido em
`codex-rs/connectors/src/plugin_config.rs`) deixou o `id` como `""`, e o Codex descarta um app com
id vazio com apenas um aviso no log. O `check_manifests.py` agora quebra o build nesse caso.

**Uma lista de ferramentas desatualizada foi corrigida criando um app novo, não reescaneando.** O
primeiro app (`asdk_app_6a9d458d…`) tinha sido escaneado antes da restrição de NFS-e e continuou
anunciando a superfície antiga. O `.app.json` aponta o segundo; se um terceiro for criado, este
arquivo é o que deve ser atualizado, e nada avisa quando ele está errado.

**A NF-e voltou em 2026-09-07, em dois passos.** Primeiro o `document_type` passou a aceitar
`nfe` nas oito ferramentas existentes, uma mudança que a contagem não revelaria. Depois voltaram
as quatro operações só de NF-e: `correct_invoice`, `invalidate_numbering`,
`list_received_invoices` e `manifest_received_invoice`. **Doze ferramentas então**, sete skills.

**As quatro ferramentas de consulta chegaram em 2026-09-10**: `lookup_fiscal_code`,
`search_fiscal_codes`, `list_fiscal_kinds` e `lookup_taxpayer`, com as skills `fiscal-lookup` e
`taxpayer-lookup`. **Dezesseis ferramentas então**, nove skills. Elas saíram recusando todo token
OAuth, porque suas rotas não carregavam escopo nenhum; o `invoice:read` foi concedido a elas no
mesmo dia, então nada precisa ser reconectado.

**Várias empresas em uma conexão, 2026-11-16** (servidor v0.3.0). Uma conexão autorizada pela
tela de consentimento pode cobrir mais de uma empresa. `list_authorized_companies` lista as
empresas com suas permissões, e toda ferramenta que toca nos documentos de uma empresa recebe
`company_id` ou `company_tax_id`; uma conexão com uma empresa só não precisa de nenhum dos dois.
O plugin só acompanhou isso um dia depois, com a skill `select-company`.

**O cadastro de clientes chegou em 2026-11-17** (servidor v0.6.0): `list_clients`, `get_client` e
`save_client`, e `issue_invoice` recebendo `client_id` e `update_client`. Um novo destinatário é
salvo como cliente depois de uma emissão bem-sucedida. **Vinte ferramentas agora**, onze skills:
`manage-clients` e `select-company` são as duas novas, e `issue-invoice` agora busca o
destinatário antes de digitá-lo.

**Uso, sincronização de recebidas e ciclo de vida de clientes chegaram em 2026-11-18** (servidor
v0.8.0): `get_usage` (plano, notas e NF-e recebidas usadas, crédito restante),
`sync_received_invoices` (consulta a SEFAZ agora; espera de uma hora depois de se atualizar),
`deactivate_client` e `reactivate_client`, e `list_invoices` filtrando por
`external_reference`. `list_clients` recebe `inactive` em vez de `include_inactive`. **Vinte e
quatro ferramentas agora.**

**Mais dez em 2026-11-20** (servidor v0.9.0): `explain_rejection`, `classify_item`,
`get_company_readiness`, `invoice_stats`, `search_cities`, `list_invalidations`, `list_webhooks`,
`create_webhook`, `delete_webhook` e `list_webhook_deliveries`, e `issue_invoice` recebendo
`discount`, `issued_at` e `contingency`. As ferramentas de webhook exigem `webhook:manage`, um
escopo extra que o cliente pede no primeiro uso e não na conexão. **Trinta e quatro ferramentas
agora**, doze skills: `manage-webhooks` é a nova.

**`update_company`, stackin-mcp#45.** Quem trabalha só na conversa não conseguia terminar o
cadastro da empresa: a prontidão dizia que faltava o `address`, nada podia gravá-lo, e o modelo
perguntou de novo nove vezes em doze minutos. `update_company` grava o endereço da própria empresa
(lido de `lookup_taxpayer` e confirmado antes pela pessoa) e, quando a pessoa os informa, os
campos fiscais, sob o novo escopo `company:write`: uma conexão feita antes dele é avisada para
reconectar a Stackin e permitir as configurações da empresa. `get_company_readiness` agora nomeia
os campos por tipo de documento e o `fix_url` do painel. **Trinta e cinco ferramentas agora**,
treze skills: `first-invoice` é a nova.

**O catálogo de itens, stackin-api#642** (no ar). `list_items`, `get_item`, `save_item`,
`deactivate_item` e `reactivate_item`, e `issue_invoice` recebendo `item_id` em cada linha: o
catálogo preenche a descrição, o preço e os códigos fiscais que a linha deixa de fora. Salvar sem
id é um upsert por `external_reference`, senão por `code`. **Quarenta ferramentas agora**,
catorze skills: `manage-items` é a nova.

**A simulação de IBS/CBS, stackin-mcp v0.12.0.** `calculate_ibs_cbs` simula IBS/CBS por item e no
total, somente leitura, sob `invoice:read`, e é coberta por `fiscal-lookup`. **Quarenta e uma
ferramentas agora**, catorze skills.

**XML recebido, consulta por DPS e a validação real, stackin-api v0.46.0.**
`get_received_invoice_xml` baixa o `procNFe` de uma NF-e recebida quando o documento completo
chegou; `consult_invoice` recebe um `dps_id` para resolver uma NFS-e `OUTCOME_UNKNOWN`;
`validate_invoice_payload` roda as regras de pré-autoridade da própria API; `create_webhook`
recebe `received_invoice.stored` e `received_invoice.full_document`. **Quarenta e duas
ferramentas agora**, catorze skills.

**Os campos da DPS na NFS-e, stackin-api v0.55.0 e stackin-mcp v0.18.0.** `issue_invoice` e
`validate_invoice_payload` recebem o grupo `nfse`, o `nbs` da linha, `conditional_discount`,
`municipal_service_code` e `internal_code`, a inscrição municipal do destinatário, o complemento
e os campos de exterior; uma NFS-e leva uma linha só e um MEI não pode enviar os campos que a API
recusa com `*_NOT_FOR_MEI`. `suggest_nbs` lista os candidatos de NBS para um código de serviço,
coberta por `fiscal-lookup`. **Quarenta e três ferramentas agora**, catorze skills.

**As leituras do painel, stackin-mcp v0.23.0.** `get_invoice_xml`, `get_received_invoice`,
`get_company_info`, `get_reference_data`, `get_integrations`, `get_account`, `get_billing` e
`notifications`, com os escopos `account:read`, `billing:read`, `notifications` e
`integration:read`. As skills `account-billing`, `notifications` e `integrations` são novas;
`consult-invoice`, `received-invoices`, `first-invoice` e `select-company` cresceram. **Cinquenta
e duas ferramentas agora**, dezessete skills.

**O conector guarda a lista de ferramentas do momento em que foi escaneado.** O app foi
autorizado às 10:48 de 2026-09-06 e a restrição de NFS-e entrou no ar às 12:00, então o ChatGPT
continuou anunciando onze ferramentas, incluindo três que o servidor já não tem. Publicar uma nova
versão do plugin e rodar **Scan Tools** é o que atualiza; a correção não está no servidor, que já
estava certo. Confira a contagem antes de testar qualquer coisa: o servidor é a verdade, e o
`scripts/check_skills.py` o lê ao vivo.

**Leia o identificador na página do conector, não na URL.** O endereço é
`chatgpt.com/plugins/plugin_asdk_app_…`, e o `plugin_` ali faz parte da rota, não do id. O campo
"App ID" da própria página é o valor que pertence aqui: `asdk_app_…`. Errar isso é silencioso:
nada valida até uma submissão falhar.

## Licença

MIT, veja [LICENSE](LICENSE).
