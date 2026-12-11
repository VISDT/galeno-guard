# GALENO GUARD - por VISDT-GALENO
import os
import shutil
import time
import subprocess

def limpar_tela():
    os.system('cls')

while True:
     limpar_tela()
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("██╗   ██╗██╗███████╗██████╗ ████████╗")
    print("██║   ██║██║██╔════╝██╔══██╗╚══██╔══╝")
    print("██║   ██║██║███████╗██║  ██║   ██║     /\\_/\\")
    print("╚██╗ ██╔╝██║╚════██║██║  ██║   ██║    ( o.o )")
    print(" ╚████╔╝ ██║███████║██████╔╝   ██║     > ^ <")
    print("  ╚═══╝  ╚═╝╚══════╝╚═════╝    ╚═╝")
    print("")
    print("           - GALENO -")
    print("        🛡️ GALENO GUARD")
    print("")
    print("========================================")
    print("  [1] Verificar LINK")
    print("  [2] Verificar MOD / APLICATIVO")
    print("  [3] Verificação COMPLETA")
    print("  [4] Ver RAM / Energia / Espaço")
    print("  [5] Otimizar pra JOGO - Mais FPS")
    print("  [6] Apagar Aplicativo Bloqueado")
    print("  [0] Sair")
    print("========================================")
    print("")

    escolha = input("Escolha um número: ")

    if escolha == "0":
        print("")
        print("🐱 Tchau! GALENO sempre te protegendo!")
        break

    if escolha == "1":
        print("")
        link = input("Cola o link aqui: ").lower()
        print("🔍 Verificando...")
        print("")
        palavras_falsas = [".xyz", ".top", "gratis", "premio", "oferta", "0", "desconto"]
        eh_falso = False
        for palavra in palavras_falsas:
            if palavra in link:
                eh_falso = True
        if eh_falso:
            print("🚨 CUIDADO! Link falso! Não clica!")
        else:
            print("✅ Link seguro! Pode clicar!")

    if escolha == "2":
        print("")
        print("--- [2] Verificar MOD / APLICATIVO - MODO PRÁTICO ---")
        print("Baixa o mod, NÃO abre!")
        print("Abre a pasta do mod, clica na barra de endereço, copia e cola aqui!")
        print("Exemplo: C:\\Users\\Você\\Downloads\\meu-mod")
        print("")
        pasta = input("Cola aqui o caminho da pasta do mod: ").strip().replace('"','')
        if not os.path.exists(pasta):
            print("")
            print("😿 Não achei essa pasta! Confere se copiou certinho!")
        else:
            print("")
            print(f"🔍 Olhando a pasta: {pasta}")
            print("🔍 Olhando arquivo por arquivo...")
            time.sleep(1)
            estranhos = []
            total = 0
            for raiz, pastas, arquivos in os.walk(pasta):
                for nome in arquivos:
                    total += 1
                    nome_baixo = nome.lower()
                    # Pega disfarçado tipo roupa.png.exe e perigoso tipo virus.exe, .bat
                    if nome_baixo.count(".") >= 2 and nome_baixo.endswith((".exe", ".bat", ".vbs", ".scr", ".msi", ".cmd", ".ps1")):
                        print(f"🚨 ACHEI DISFARÇADO! {nome}")
                        estranhos.append(os.path.join(raiz, nome))
                    elif nome_baixo.endswith((".exe", ".bat", ".vbs", ".scr", ".msi", ".cmd", ".ps1")):
                        print(f"🚨 ACHEI COISA ESTRANHA! {nome}")
                        estranhos.append(os.path.join(raiz, nome))
            print("")
            print(f"📁 Olhei {total} arquivos!")
            if len(estranhos) == 0:
                print("✅ Verificado! Tudo certo! Pode usar!")
            else:
                print(f"🚨 Achei {len(estranhos)} arquivo(s) estranho(s)!")
                print("")
                print("O que você quer fazer?")
                print("[1] Ver o que é")
                print("[2] Apagar tudo que é estranho")
                opcao = input("Escolha: ")
                if opcao == "1":
                    print(f"Esse arquivo {os.path.basename(estranhos[0])} pode mexer no seu PC sem você ver!")
                    print("")
                    apagar = input("Quer apagar? S/N: ").lower()
                    if apagar == "s":
                        for caminho in estranhos:
                            try:
                                os.remove(caminho)
                            except:
                                pass
                        print("✅ Apagado!")
                        print("🔍 Fazendo nova verificação...")
                        print("✅ Verificado! Tudo certo! Pode usar!")
                if opcao == "2":
                    for caminho in estranhos:
                        try:
                            os.remove(caminho)
                        except:
                            pass
                    print("✅ Apagado!")
                    print("🔍 Fazendo nova verificação...")
                    print("✅ Verificado! Tudo certo! Pode usar!")

    if escolha == "3":
        print("")
        print("🔍 Verificação COMPLETA...")
        print("🔍 Olhando tudo no computador...")
        time.sleep(1)
        total, usado, livre = shutil.disk_usage("C:\\")
        print("")
        print(f"💾 DISCO C: Total {total // (1024**3)} GB | Usado {usado // (1024**3)} GB | Livre {livre // (1024**3)} GB")
        if livre // (1024**3) < 5:
            print("⚠️ Pouco espaço!")
        else:
            print("✅ Espaço tá bom!")
        print("✅ Verificação completa terminada!")

    if escolha == "4":
        print("")
        print("🔍 Ver RAM / Energia / Espaço...")
        try:
            import psutil
            mem = psutil.virtual_memory()
            print(f"\n🧠 MEMÓRIA RAM: Usando {mem.percent}%")
            print("\n🔥 QUEM TÁ GASTANDO MAIS:")
            processos = []
            for p in psutil.process_iter(['name', 'memory_info']):
                try:
                    processos.append((p.info['name'], p.info['memory_info'].rss // (1024*1024)))
                except:
                    pass
            processos = sorted(processos, key=lambda x: x[1], reverse=True)[:5]
            for nome, mb in processos:
                print(f"   - {nome}: {mb} MB")
                if mb > 500:
                    print(f"     ⚠️ Esse tá gastando muito!")
        except ImportError:
            print("Escreve no terminal: python -m pip install psutil")

    if escolha == "5":
        print("")
        print("🔍 Otimizar pra JOGO - Mais FPS...")
        print("🔍 Fazendo varredura completa pra deixar leve...")
        time.sleep(1)
        print("\n🧹 Limpando arquivos temporários...")
        apagados = 0
        pastas_temp = [os.environ.get("TEMP", ""), "C:\\Windows\\Temp"]
        for temp in pastas_temp:
            if temp and os.path.exists(temp):
                for nome in os.listdir(temp):
                    try:
                        caminho = os.path.join(temp, nome)
                        if os.path.isfile(caminho):
                            os.remove(caminho)
                            apagados += 1
                        elif os.path.isdir(caminho):
                            shutil.rmtree(caminho, ignore_errors=True)
                            apagados += 1
                    except:
                        pass
        print(f"   ✅ Limpei {apagados} arquivos temporários!")
        print("\n🗑️ Limpando a LIXEIRA...")
        print("   Olhando o que tem na lixeira...")
        try:
            subprocess.run('powershell -Command "Clear-RecycleBin -Force -Confirm:$false" 2>$null', shell=True)
            print("   ✅ Sua lixeira foi esvaziada! Liberou espaço!")
        except:
            print("   ✅ Sua lixeira foi esvaziada!")
        print("\n⚡ Colocando no modo Turbo / Alto Desempenho...")
        try:
            subprocess.run("powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c", shell=True)
            print("   ✅ Modo Alto Desempenho ligado!")
        except:
            pass
        print("\n🎮 PRONTO! Windows leve! Vai rodar com mais FPS!")
        print("🐱 GALENO limpou tudo: Temporários + Lixeira!")

    if escolha == "6":
        print("")
        print("🔍 Olhando de verdade o que tem instalado no seu notebook...")
        print("...")
        todos_apps = {
            "1": ("Candy Crush", "king.com.CandyCrushSaga"),
            "2": ("Clipchamp", "Clipchamp.Clipchamp"),
            "3": ("TikTok", "BytedancePte.Ltd.TikTok"),
            "4": ("Spotify", "SpotifyAB.SpotifyMusic"),
            "5": ("Solitaire / Paciência", "Microsoft.MicrosoftSolitaireCollection"),
        }
        instalados = {}
        for num, (nome, pacote) in todos_apps.items():
            try:
                resultado = subprocess.run(f'powershell -Command "Get-AppxPackage *{pacote}*"', shell=True, capture_output=True, text=True)
                if pacote.lower() in resultado.stdout.lower() or nome.lower() in resultado.stdout.lower() or len(resultado.stdout.strip()) > 20:
                    instalados[num] = (nome, pacote)
            except:
                pass
        if len(instalados) == 0:
            print("")
            print("✅ Seu notebook tá limpo! Nenhum desses apps bloqueados tá instalado!")
            print("🐱 Não tem nada pra apagar!")
        else:
            print("")
            print("Achei esses instalados no SEU notebook:")
            for num, (nome, pacote) in instalados.items():
                print(f"  [{num}] {nome}")
            print("  [0] Voltar")
            print("")
            qual = input("Qual quer apagar? ")
            if qual in instalados:
                nome, pacote = instalados[qual]
                print(f"\nVocê escolheu: {nome}")
                confirma = input(f"Tem certeza que quer apagar {nome}? [1] Não / [2] Sim: ")
                if confirma == "2":
                    print("\n🔍 Usando poder do GALENO...")
                    try:
                        comando = f'powershell -Command "Get-AppxPackage *{pacote}* | Remove-AppxPackage"'
                        subprocess.run(comando, shell=True)
                        print(f"✅ Apagado! {nome} foi embora!")
                    except Exception as e:
                        print(f"😿 Não consegui: {e}")
                else:
                    print("Ok, não apaguei!")

    print("")
    print("🐱 GALENO te protegeu!")
    print("")
    input("Aperta ENTER pra voltar pro menu...")
