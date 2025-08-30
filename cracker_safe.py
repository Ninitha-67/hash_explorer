# cracker_safe.py
import argparse
from hash_utils import identify_hash, hash_text, verify_plaintext_matches_hash
from rules import generate_variants
from strength import password_strength

def main():
    p = argparse.ArgumentParser(prog='hash_explorer', description='Safe Hash Explorer & Password Safety Toolkit')
    sub = p.add_subparsers(dest='cmd', required=True)

    idp = sub.add_parser('identify', help='Identify probable hash algorithm')
    idp.add_argument('hash', help='Hash string to identify')

    hashp = sub.add_parser('hash', help='Hash a plaintext')
    hashp.add_argument('text', help='Plaintext to hash')
    hashp.add_argument('--algo', default='sha256', help='Hash algorithm (sha256 default)')

    ver = sub.add_parser('verify', help='Verify plaintext against a hash (you must supply the plaintext)')
    ver.add_argument('text', help='Plaintext')
    ver.add_argument('hash', help='Target hash')
    ver.add_argument('--algo', default=None, help='Optional algorithm override')

    var = sub.add_parser('variants', help='Generate variants for a given word (for training/defense)')
    var.add_argument('word', help='Base word to generate variants for')
    var.add_argument('--max', type=int, default=50, help='Max variants')

    ss = sub.add_parser('strength', help='Check password strength')
    ss.add_argument('password', help='Password to score')

    args = p.parse_args()

    if args.cmd == 'identify':
        print('Probable algorithm:', identify_hash(args.hash))
    elif args.cmd == 'hash':
        print(f'{args.algo} ->', hash_text(args.text, args.algo))
    elif args.cmd == 'verify':
        ok = verify_plaintext_matches_hash(args.text, args.hash, algo=args.algo)
        print('Match' if ok else 'No match')
    elif args.cmd == 'variants':
        print('Variants:\n' + '\n'.join(generate_variants(args.word, max_comb=args.max)))
    elif args.cmd == 'strength':
        print(password_strength(args.password))

if __name__ == '__main__':
    main()
