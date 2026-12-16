# Sua nota fiscal. Até pelo chat.

Emita, consulte, corrija e cancele NF-e e NFS-e dentro do Claude. A Stackin confere os dados e só emite depois do seu sim.

Plugin da Stackin para o Claude e o Claude Code: emita nota fiscal eletrônica pelo chat com MCP (Model Context Protocol).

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

Para conectar, vá direto para [Instalação](#instalação). Dúvidas: [documentação da Stackin](https://docs.stackin.io/mcp).

## O que é

O plugin Stackin para Claude é uma API fiscal brasileira que você usa pelo chat: ele conecta o Claude
ao servidor MCP hospedado da Stackin, com cinquenta e duas ferramentas e dezessete skills para
documentos fiscais brasileiros. O Claude conversa com a Stackin, e a Stackin conversa com a
SEFAZ e com os webservices municipais de NFS-e. Não há SDK para instalar, XML para assinar nem
certificado no cliente.

## Para quem é

- **Empresas que emitem NF-e ou NFS-e** e querem emitir pedindo, com uma confirmação antes de qualquer emissão.
- **Escritórios de contabilidade** que atendem várias empresas e precisam de uma conexão só para alcançar todas.
- **Desenvolvedores e integradores** que querem o Claude lendo, emitindo e conciliando notas.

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

## Instalação

Instale o plugin pelo diretório de plugins do Claude. Ele traz as dezessete skills e conecta o Claude ao servidor MCP da Stackin; não há nada para configurar. Na primeira chamada o Claude abre o login da Stackin no navegador e guarda a sessão para você. O servidor usa transporte streamable-http, com homologação e produção fixadas na conexão que você autorizou.

O passo a passo para cada ferramenta (Claude Code, Claude.ai, Claude Desktop, Cursor, Codex, ChatGPT e Gemini) está na [documentação da Stackin](https://docs.stackin.io/mcp).

## Autenticação

**Login pela Stackin (OAuth).** É o padrão: o Claude abre o login e a conexão fica ligada ao ambiente que você autorizou. O plugin não pede nem guarda segredo seu.

**Chave de API.** Crie uma em [app.stackin.io](https://app.stackin.io); ela já carrega o ambiente. A [documentação da Stackin](https://docs.stackin.io/mcp) mostra como usá-la sem as skills. Consultas de conta, plano e notificações leem uma pessoa, não uma empresa, então exigem o login pela Stackin.

## Skills

Uma skill só existe onde a ordem das operações, ou uma regra fiscal, acrescenta algo que a
descrição de uma ferramenta não carrega sozinha.

| Skill | O que faz |
|---|---|
| `issue-invoice` | Escolhe o documento certo, confere se a empresa está pronta, busca o cliente e cada item, valida e emite depois da sua confirmação |
| `first-invoice` | Leva uma empresa de "não pronta" ao primeiro documento: prontidão, dados da empresa, um teste em homologação e depois produção |
| `consult-invoice` | Encontra um documento, lê status, PDF e XML, resolve uma NFS-e de resultado desconhecido e conta documentos |
| `cancel-invoice` | Cancela um documento autorizado depois de confirmar e avisa quando a carta de correção é a ferramenta certa |
| `diagnose-invoice` | Lê o código de rejeição, explica e escolhe entre reemitir e corrigir |
| `correct-invoice` | Envia uma carta de correção (CC-e) contra uma NF-e autorizada |
| `invalidate-numbering` | Inutiliza uma faixa de numeração de NF-e que foi reservada e nunca usada |
| `received-invoices` | Lê as NF-e que outras empresas emitiram contra a sua, baixa o XML e responde a elas |
| `fiscal-lookup` | Resolve um NCM, CFOP ou CEST antes de emitir e simula IBS/CBS |
| `taxpayer-lookup` | Confirma de quem é um CNPJ |
| `manage-clients` | Busca, salva e corrige os clientes salvos |
| `manage-items` | Busca, salva e corrige o catálogo de produtos e serviços |
| `select-company` | Escolhe para qual empresa uma chamada age quando uma conexão cobre várias |
| `account-billing` | Lê o plano, o uso, o extrato de créditos e os pacotes à venda; nunca compra créditos nem muda de plano |
| `notifications` | Lê a caixa de entrada, não lidas primeiro, e marca como lida só quando pedido |
| `integrations` | Lê os pedidos e as solicitações de dados da loja Nuvemshop conectada, somente leitura |
| `manage-webhooks` | Cadastra, altera, remove e confere endpoints que recebem eventos de documentos |

## FAQ

**Preciso de certificado digital (A1/A3) no Claude?** Não. O certificado é enviado uma vez em
[app.stackin.io](https://app.stackin.io) e fica no servidor da Stackin.

**Funciona em produção ou só em homologação?** Os dois. O ambiente é fixado na conexão que você
autorizou ou na chave de API; não há nada para escolher a cada chamada.

**Posso usar o servidor sem este plugin?** Sim, é um servidor MCP comum. O plugin acrescenta as
skills e poupa a configuração manual.

## Suporte e links

- Suporte: [app.stackin.io/support](https://app.stackin.io/support) ou support@stackin.io
- [Documentação](https://docs.stackin.io/mcp)
- [Política de privacidade](https://app.stackin.io/privacy)
- [Termos de serviço](https://app.stackin.io/terms)
- [Código e issues](https://github.com/stackin-io/stackin-mcp-plugin)

## Licença

MIT.
