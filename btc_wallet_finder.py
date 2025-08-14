from mnemonic import Mnemonic
import bip32utils

def phrase_to_btc_address(phrase):
    mnemo = Mnemonic("english")
    if not mnemo.check(phrase):
        print("Invalid mnemonic phrase!")
        return

    seed = mnemo.to_seed(phrase)
    bip32_root_key_obj = bip32utils.BIP32Key.fromEntropy(seed)
    # Standard Bitcoin derivation path: m/44'/0'/0'/0/0
    child_key = bip32_root_key_obj.ChildKey(44 + bip32utils.BIP32_HARDEN).ChildKey(0 + bip32utils.BIP32_HARDEN).ChildKey(0 + bip32utils.BIP32_HARDEN).ChildKey(0).ChildKey(0)
    
    address = child_key.Address()
    print(f"Your Bitcoin address: {address}")

if __name__ == "__main__":
    phrase = input("Enter your 12-word mnemonic phrase: ").strip()
    phrase_to_btc_address(phrase)