from datetime import datetime
import os
import requests

def rodar():

    pdf_url = "https://diogrande.campogrande.ms.gov.br/download_edicao/eyJjb2RpZ29kaWEiOiIxMDIzOSJ9.pdf"

    # pasta nova
    pasta = r"D:\robo_empresa\teste automacao"
    os.makedirs(pasta, exist_ok=True)

    # nome com data/hora (evita sobrescrever)
    agora = datetime.now()
    nome = agora.strftime("teste_%Y-%m-%d_%H-%M-%S.pdf")

    caminho = os.path.join(pasta, nome)

    try:
        response = requests.get(pdf_url, verify=False, timeout=30)

        if response.status_code == 200:
            with open(caminho, "wb") as f:
                f.write(response.content)

            print("✔ Download concluído:", caminho)
        else:
            print("❌ Erro HTTP:", response.status_code)

    except Exception as e:
        print("❌ Erro:", str(e))


if __name__ == "__main__":
    rodar()