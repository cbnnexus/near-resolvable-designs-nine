"""Rebuild the certificates and exhaustively check the resulting schedules."""
import argparse
import json
from pathlib import Path

import build
import build_136
import build_406
import build_793
import build316
import build568
import build649
import build946
import jordan82
import mixed
from check import check, controls, require

HERE = Path(__file__).resolve().parent
ORDERS = (82, 136, 145, 217, 235, 298, 316, 325, 406, 451, 460, 469, 559,
          568, 649, 766, 775, 784, 793, 847, 856, 865, 892, 946, 955, 973)


def load(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def construct(v):
    if v == 82:
        return jordan82.small()
    if v == 892:
        return jordan82.large(jordan82.small())
    if v in (217, 325):
        return mixed.construct(v, load('mixed.json')[str(v)])
    if v == 136:
        return build_136.build_136(load('starter136.json'))
    if v == 793:
        return build_793.build_793(load('sol_793_frame.json')['base_blocks'])
    if v == 316:
        return build316.develop(load('sol316.json'))
    if v == 406:
        return build_406.build_406(load('sol_406_frame.json'))
    if v == 568:
        return build568.develop(load('sol568.json'))
    if v == 649:
        return build649.develop(load('sol649.json'))
    if v == 946:
        return build946.develop(load('sol946.json'))
    recipe = load('recipe.json')
    frames = recipe['settled'] + recipe['morales_frames']
    f, = [frame for frame in frames if frame['v'] == v]
    h = f['h']
    require(f['case'] == f'({v},9,8)' and 9*f['t']+1 == v == h*f['q']+1,
            'frame parameters')
    ok, msg = build.verify_frame_differences(f)
    require(ok, msg)
    small = {**recipe['fillings'], **load('morales.json')}
    filling = build.build_filling_nrb(small[str(h)])
    check(h+1, filling)
    return build.build_nrb_schedule(f, {h: filling})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='*', help='default: all orders')
    parser.add_argument('--export', type=Path, help='folder for full schedules')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run without -O to enable all starter checks.')
    if args.export:
        args.export.mkdir(parents=True, exist_ok=True)
    totals = [0, 0, 0]
    print('v   t   rounds   blocks   pairs')
    for v in args.orders or ORDERS:
        if v not in ORDERS:
            parser.error(f'unsupported order {v}')
        rounds = construct(v)
        stats = check(v, rounds)
        controls(v, rounds)
        print(v, (v-1)//9, *stats, 'PASS', flush=True)
        totals = [a+b for a,b in zip(totals,stats)]
        if args.export:
            path = args.export / f'{v}.json'
            path.write_text(json.dumps(rounds, separators=(',', ':')), encoding='ascii')
    print('Total rounds, blocks, pairs:', *totals)


if __name__ == '__main__':
    main()
