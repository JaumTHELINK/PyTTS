import pyttsx3

# Texto do resumo
texto = """
 Resumo de Estudos – Sistemas Distribuídos (Parte 1)
Diferença entre sistemas centralizados e distribuídos
Centralizados:
- Um único servidor controla tudo.
- Cliente-servidor tradicional.
- Se o servidor falhar, todo o sistema para.
Distribuídos:
- Vários computadores autônomos (nós) conectados em rede.
- Para o usuário, parece um sistema único e coerente.
- Mais tolerância a falhas e melhor aproveitamento de recursos.

Principais características:
- Compartilhamento de recursos
- Transparência
- Abertura
- Escalabilidade
- Tolerância a falhas
- Heterogeneidade

Tipos de sistemas distribuídos:
- Computação distribuída (Clusters, Grids)
- Sistemas de informação distribuídos (middleware: RPC, RMI)
- Sistemas distribuídos pervasivos

 Parte 2 – Middleware e Computação em Nuvem
Middleware: camada que mascara heterogeneidade, facilita comunicação e compartilhamento.
Benefícios: confiabilidade, desempenho, economia.
Desafios: complexidade, comunicação/coerência, segurança (LGPD).
Cloud Computing: alta disponibilidade, escalabilidade, modelos SaaS, PaaS, IaaS.

 Parte 3 – Sistemas de Arquivos Distribuídos
Acesso remoto, upload/download, VFS.
Requisitos: transparência, escalabilidade, concorrência, consistência, segurança.
Exemplos: GFS, multimídia distribuídos, P2P.

 Parte 4 – Sistemas Multimídia Distribuídos
Fluxos contínuos de áudio, vídeo e texto.
QoS: largura de banda, latência, perda de pacotes.
Aplicações: YouTube, Netflix, Spotify, WhatsApp.

 Parte 5 – Sistemas de Armazenamento Peer-to-Peer (P2P)
Rede descentralizada, clientes e servidores.
Características: descentralização, volatilidade, escalabilidade.
Técnicas: overlay, replicação, checksums, tit-for-tat.
Tipos: estruturados (DHT), não-estruturados (BitTorrent), híbridos.
Exemplos: Napster, BitTorrent.

 Parte 6 – Modelos de Computação Distribuída
Modelos físicos: gerações de sistemas.
Modelos arquiteturais: cliente-servidor, P2P, híbridos.
Modelos fundamentais: interação (latência, clocks), falhas (omissão, bizantinas), segurança (criptografia, autenticação, DoS).

 Parte 7 – Arquiteturas de Sistemas Distribuídos (Parte 1)
Estilos arquitetônicos: camadas, objetos, dados, eventos.
Arquiteturas centralizadas: cliente-servidor.
Arquiteturas descentralizadas: P2P estruturado, não-estruturado, superpares.
Arquiteturas híbridas: edge-servers, sistemas colaborativos.

 Parte 8 – Arquiteturas de Sistemas Distribuídos (Parte 2)
Comunicação direta (sockets) e indireta (grupos, pub/sub, filas).
Invocação remota: RPC, RMI, Web Services.
Problemas clássicos: produtor/consumidor, jantar dos filósofos.
Questões típicas: RPC vs RMI, comunicação direta vs indireta.
"""


# Inicializar engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)   # velocidade
engine.setProperty("volume", 1.0) # volume máximo

# Salvar em áudio
engine.save_to_file(texto, "resumo_distribuicaoP1.mp3")
engine.runAndWait()

print("Áudio gerado: resumo_distribuiçãoP1.mp3")
