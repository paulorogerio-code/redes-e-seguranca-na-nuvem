"""Detetive de Redes: qual computador tentou invadir o servidor da escola?

O aluno lê os logs, conta os IPs e identifica o padrão de ataque.
Conceitos: lista de tuplas, Counter, laço for, leitura de logs.
"""

from collections import Counter

LOGS = [
    ("18:20", "192.168.0.42", "login recusado"),
    ("18:21", "192.168.0.17", "login aceito"),
    ("18:21", "192.168.0.42", "login recusado"),
    ("18:22", "192.168.0.42", "login recusado"),
    ("18:23", "192.168.0.30", "login aceito"),
    ("18:24", "192.168.0.42", "login recusado"),
    ("18:25", "192.168.0.42", "login recusado"),
]


def mostrar_logs():
    print("\nHorário | IP            | Evento")
    for horario, ip, evento in LOGS:
        print(f"{horario}   | {ip} | {evento}")


def contar_ips():
    contagem = Counter(ip for _, ip, _ in LOGS)
    print("\nAcessos por IP:")
    for ip, total in contagem.most_common():
        print(f"  {ip}: {total} acessos")
    return contagem


def main():
    print("O servidor da escola registrou tentativas estranhas de login.")
    input("Aperte Enter para ver os logs...")
    mostrar_logs()
    input("\nAperte Enter para contar os acessos por IP...")
    contar_ips()
    print("\nPergunta de detetive: qual IP tentou entrar várias vezes e sempre foi recusado?")
    resposta = input("Digite o IP suspeito: ").strip()
    if resposta == "192.168.0.42":
        print("\nCorreto! Cinco logins recusados seguidos: isso se chama força bruta.")
        print("Defesa: bloquear o IP após algumas tentativas e usar senhas fortes com 2FA.")
    else:
        print("\nNão é esse. Compare a quantidade de acessos com o tipo de evento no log.")


if __name__ == "__main__":
    main()
