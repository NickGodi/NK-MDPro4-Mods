"""MDPro4 1.0.9 Zona Central v2, Windows x64; patches only the original Auto call."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack_from

BASE = 'EF7F253098255F002565E767D51D9137BBFD8D04E46D00DA6B3B31C6DBD591DA'
V1 = 'BF84DD8066F6E9E8C0C40ED0D112D024442BEF6F60D528EE25F039360EBD591C'
METADATA = 'DD7B65DBB98854D793E431B40CF6D840CFE30B70FB5360D2D876A2C2AC967EF1'
STUB, CALL, SIZE = 0x6ff910, 0xb2556a, 0x230
CAVE_CAP = 0x6ffa00 - STUB
OLD_STUB = bytes.fromhex('f7c2e0ffffff7517f6c2047407ba04000000eb0b448bca4183e10a410f45d1e92c6a3d00')
OLD_CALL = bytes.fromhex('e8a199bdff')
BASE_CALL = bytes.fromhex('e8f103fbff')
MONSTERS = (4, 2, 8, 1, 16, 32, 64)
SPELLS = (0x400, 0x200, 0x800, 0x100, 0x1000)
SELECT_RVA = 0xad6f60


def digest(data):
    return sha256(data).hexdigest().upper()


def code():
    b, labels, refs = bytearray(), {}, []
    def emit(h):
        b.extend(bytes.fromhex(h))
    def target(name):
        labels[name] = len(b)
    def branch(op, name):
        emit(op)
        refs.append((len(b), name))
        b.append(0)
    def exclude(allowed, fallback):
        emit('f7 c2')                # test edx, ~allowed
        b.extend(pack('<I', ~allowed & 0xffffffff))
        branch('75', fallback)       # jnz
    def rank(options):
        for bit in options:
            emit('b8')               # mov eax, bit
            b.extend(pack('<I', bit))
            emit('85 c2')             # test edx, eax
            branch('75', 'select')
    exclude(0x7f, 'spells')
    rank(MONSTERS)
    branch('eb', 'dispatch')         # a zero mask is unchanged
    target('spells')
    exclude(0x1f00, 'dispatch')
    rank(SPELLS)
    branch('eb', 'dispatch')
    target('select')
    emit('89 c2')                    # mov edx,eax; keep one legal bit
    target('dispatch')
    emit('e9')                       # tail-call original, stack/args intact
    b.extend(pack('<i', SELECT_RVA - (STUB + 0xc00 + len(b) + 4)))
    for offset, label in refs:
        b[offset:offset+1] = pack('<b', labels[label] - offset - 1)
    assert len(b) <= CAVE_CAP
    return bytes(b)


def execute_for_test(b, edx):
    """Emulate the small emitted instruction subset, not a reimplementation of ranking."""
    pc = eax = 0
    zf = True
    for _ in range(100):
        op = b[pc]
        if b[pc:pc+2] == b'\xf7\xc2':
            zf = not (edx & unpack_from('<I', b, pc+2)[0])
            pc += 6
        elif op == 0xb8:
            eax = unpack_from('<I', b, pc+1)[0]
            pc += 5
        elif b[pc:pc+2] == b'\x85\xc2':
            zf = not (edx & eax)
            pc += 2
        elif op in (0x75, 0xeb):
            pc += 2 + (unpack_from('<b', b, pc+1)[0] if op == 0xeb or not zf else 0)
        elif b[pc:pc+2] == b'\x89\xc2':
            edx, pc = eax, pc+2
        elif op == 0xe9:
            assert STUB + 0xc00 + pc + 5 + unpack_from('<i', b, pc+1)[0] == SELECT_RVA
            return edx
        else:
            raise AssertionError((op, pc))
    raise AssertionError('unexpected loop')


def test(b):
    # Declarative ranks by physical column, packed as the game lays them out.
    order_m = sorted(enumerate((4, 2, 1, 3, 5, 6, 7)), key=lambda pair: pair[1])
    order_s = sorted(enumerate((4, 2, 1, 3, 5), 8), key=lambda pair: pair[1])
    for mask in range(1 << 16):
        order = order_m if mask & ~0x7f == 0 else order_s if mask & ~0x1f00 == 0 else ()
        want = next((1 << seq for seq, _ in order if mask & (1 << seq)), mask)
        assert execute_for_test(b, mask) == want, (mask, want)
    for bit in range(16, 32):
        for mask in (0, 0x04, 0x7f, 0x1f00, 0xffff):
            value = mask | (1 << bit)
            assert execute_for_test(b, value) == value
    print('65616 masks OK (legal fields, fallback, native tail jump)')


def patch(raw, allow_other_mods=False):
    sha = digest(raw)
    if not allow_other_mods and sha not in (BASE, V1):
        raise ValueError('DLL incompatível: use a build Windows 1.0.9 identificada.')
    old_size, va, raw_size, raw_start = unpack_from('<IIII', raw, SIZE)
    if raw[SIZE-8:SIZE-3] != b'.text' or (va,raw_size,raw_start) != (0x1000,0x6ff600,0x400):
        raise ValueError('Layout .text incompatível.')
    base = raw[CALL:CALL+5]
    if base not in (BASE_CALL, OLD_CALL):
        raise ValueError('Chamada original/Zona Central v1 não localizada.')
    cave = raw[STUB:STUB+CAVE_CAP]
    allowed = OLD_STUB if base == OLD_CALL else b''
    if cave != allowed.ljust(CAVE_CAP, b'\0'):
        raise ValueError('Área do mod foi alterada por outro patch.')
    stub = code()
    mdl = STUB - raw_start + len(stub)
    b = bytearray(raw)
    b[SIZE:SIZE+4] = pack('<I', max(old_size, mdl))
    b[STUB:STUB+len(stub)] = stub
    b[CALL:CALL+5] = OLD_CALL
    assert len(raw) == len(b)
    assert raw[:SIZE] == b[:SIZE] and raw[SIZE+4:STUB] == b[SIZE+4:STUB]
    assert raw[STUB+len(stub):CALL] == b[STUB+len(stub):CALL] and raw[CALL+5:] == b[CALL+5:]
    return b


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, default=Path(r'D:\Apps\MDPro4'))
    parser.add_argument('--input', type=Path)
    parser.add_argument('--output', type=Path, default=Path(__file__).parent/'JogoPatcheado'/'GameAssembly.ZonaCentral-v2.dll')
    parser.add_argument('--combine', action='store_true', help='allow a compatible input with unrelated mods')
    parser.add_argument('--test-only', action='store_true')
    args = parser.parse_args()
    test(code())
    if not args.test_only:
        src = (args.input or args.game/'GameAssembly.dll').resolve()
        dst = args.output.resolve()
        if dst.is_relative_to(args.game.resolve()) or dst == src:
            raise ValueError('Destino deve ficar fora da instalação.')
        if digest((args.game/'MDPro4_Data'/'il2cpp_data'/'Metadata'/'global-metadata.dat').read_bytes()) != METADATA:
            raise ValueError('Metadados incompatíveis.')
        out = patch(src.read_bytes(), args.combine)
        with dst.open('xb') as f:
            f.write(out)
        assert dst.read_bytes() == out
        print(f'{dst}\nSHA-256 {digest(out)}')

