


import pandas as pd
import pyautogui
import time

# 1. Configurações Iniciais
pyautogui.PAUSE = 1
tabela = pd.read_csv("postagem-pinterest.csv") 
tabela.columns = tabela.columns.str.strip() # Limpa os espaços das colunas

# 2. Abrir o Sistema (Pinterest)
pyautogui.press("win")     
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(2)


# Digite o link direto da sua página de criar pin ou home

# Cole o link que você mencionou entre as aspas:
pyautogui.write("https://br.pinterest.com/pin-creation-tool/") 
pyautogui.press("enter")
time.sleep(5) # Tempo para o site carregar e você já estar logado


#for linha in tabela.index:
# Pega as informações da linha atual
# Como usamos o .strip(), agora os nomes não têm espaços extras!chrome


# imagem = str(tabela.loc[linha, "link_imagem"])
#titulo = str(tabela.loc[linha, "titulo"])
#desc = str(tabela.loc[linha, "descricao"])
#link = str(tabela.loc[linha, "link_destino"])

    #print(f"Postando agora: {titulo}")

    
# ESPERA IMPORTANTE: O Pinterest demora para carregar os botões
print("Aguardando 8 segundos para o site carregar totalmente...")
time.sleep(8)

print("Tentando clicar na área de upload...")
pyautogui.moveTo(540, 464) 
pyautogui.click(clicks=2, interval=0.25) # Clique duplo para garantir foco

pyautogui.sleep(3)

pyautogui.write("cha_branco")
pyautogui.press("enter")
pyautogui.sleep(4)

pyautogui.press("tab")
pyautogui.press("tab")
pyautogui.press("tab")

pyautogui.press("tab")
pyautogui.press("tab")

pyautogui.write("Kit Coala Laundry 1 Lava Roupas 5L + 2 Amaciantes de 1L cada - Chá Branco")
pyautogui.press("tab")
pyautogui.write("Kit Coala Laundry Chá Branco Luxo e Perfume em Cada Lavagem! Transforme a tarefa de lavar roupa em um ritual de cuidado e elegância.")
pyautogui.press("tab")
pyautogui.write("https://s.shopee.com.br/1gCZ6SX9DS")
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.press("tab")
pyautogui.press("tab")
pyautogui.press("tab")
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.sleep(3)
pyautogui.click(x=1295, y=224)






    



   