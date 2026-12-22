"""Demonstração educacional: cifra autenticada, hash e assinatura digital.

Dados 100% fictícios. Usa só bibliotecas revisadas (hashlib e `cryptography`).
NÃO é um modelo para produção: chaves aqui vivem na memória e somem ao final.
Em produção, chaves ficam em um cofre/KMS e há política de rotação e backup.

Como rodar:  pip install cryptography   e depois   python cripto_demo.py
"""
import hashlib
import os

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

mensagem = "Transferir R$ 100,00 para Maria (dados fictícios)".encode("utf-8")

# 1) Cifragem e decifragem: AES-256-GCM (confidencialidade + integridade) ---------
chave = AESGCM.generate_key(bit_length=256)   # 32 bytes aleatórios do sistema
nonce = os.urandom(12)                        # único por mensagem; nunca reutilize com a mesma chave
cifrado = AESGCM(chave).encrypt(nonce, mensagem, None)
print("1) texto cifrado:", cifrado.hex()[:48] + "...")
print("   decifrado    :", AESGCM(chave).decrypt(nonce, cifrado, None).decode())

adulterado = bytearray(cifrado)
adulterado[0] ^= 1                            # um único bit alterado no caminho
try:
    AESGCM(chave).decrypt(nonce, bytes(adulterado), None)
except Exception as erro:
    print("   adulterado   : decifragem recusada ->", type(erro).__name__)

# 2) Hash: SHA-256 e o efeito de mudar um caractere ----------------------------------
h1 = hashlib.sha256(b"Pagar R$ 100,00").digest()
h2 = hashlib.sha256(b"Pagar R$ 900,00").digest()
bits = sum(bin(a ^ b).count("1") for a, b in zip(h1, h2))
print("2) SHA-256 'Pagar R$ 100,00':", h1.hex()[:32] + "...")
print("   SHA-256 'Pagar R$ 900,00':", h2.hex()[:32] + "...")
print(f"   bits diferentes: {bits} de 256")

# 3) Assinatura digital: Ed25519 -------------------------------------------------------
privada = Ed25519PrivateKey.generate()
publica = privada.public_key()
assinatura = privada.sign(mensagem)
publica.verify(assinatura, mensagem)          # levanta exceção se for inválida
print("3) assinatura válida para a mensagem original")
try:
    publica.verify(assinatura, mensagem.replace(b"100", b"900"))
except InvalidSignature:
    print("   mensagem alterada: assinatura INVÁLIDA")
