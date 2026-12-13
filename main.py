from collections import Counter
from itertools import permutations
from time import perf_counter


def validate(a):
    n = len(a)
    if not n or any(len(r) != n for r in a):
        raise ValueError('Matritsa kvadrat bo‘lishi kerak.')
    if any(a[i][j] not in (0, 1) or a[i][j] != a[j][i] or (i == j and a[i][j]) for i in range(n) for j in range(n)):
        raise ValueError('Oddiy yo‘naltirilmagan graf kerak: 0/1, simmetrik, diagonal 0.')


def components(a):
    unseen = set(range(len(a)))
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            u = stack.pop()
            size += 1
            for v in list(unseen):
                if a[u][v]:
                    unseen.remove(v)
                    stack.append(v)
        sizes.append(size)
    return sorted(sizes)


def invariants(a, b):
    checks = [('Tugunlar', len(a), len(b)), ('Qirralar', sum(map(sum,a))//2, sum(map(sum,b))//2), ('Darajalar', sorted(map(sum,a)), sorted(map(sum,b))), ('Komponentalar o‘lchami', components(a), components(b))]
    for name, x, y in checks:
        print(f'  {name}: {x} / {y}: {"MOS" if x == y else "MOS EMAS"}')
    return all(x == y for _, x, y in checks)


def verify(a, b, f):
    n = len(a)
    return len(b) == n and f is not None and len(f) == n and set(f) == set(range(n)) and all(a[i][j] == b[f[i]][f[j]] for i in range(n) for j in range(n))


def brute_force(a, b):
    if len(a) != len(b):
        return None
    for f in permutations(range(len(a))):
        if verify(a,b,f):
            return list(f)
    return None


def backtracking(a,b):
    n = len(a)
    if n != len(b):
        return None
    f = []
    used = set()
    def search():
        i = len(f)
        if i == n:
            return f.copy()
        for j in range(n):
            if j in used or sum(a[i]) != sum(b[j]):
                continue
            if all(a[i][k] == b[j][f[k]] for k in range(i)):
                f.append(j)
                used.add(j)
                result = search()
                if result is not None:
                    return result
                used.remove(j)
                f.pop()
        return None
    return search()


def wl(a,b):
    if len(a) != len(b):
        return False
    n = len(a)
    ca = cb = [0]*n
    while True:
        palette = {}
        def refine(g,c):
            signatures = [(c[i], tuple(sorted(c[j] for j in range(n) if g[i][j]))) for i in range(n)]
            return [palette.setdefault(s,len(palette)) for s in signatures]
        na, nb = refine(a,ca), refine(b,cb)
        if Counter(na) != Counter(nb):
            return False
        if len(set(na)) == len(set(ca)):
            return True
        ca, cb = na, nb


def vf2(a,b):
    import networkx as nx
    def graph(m):
        g = nx.Graph()
        g.add_nodes_from(range(len(m)))
        g.add_edges_from((i,j) for i in range(len(m)) for j in range(i+1,len(m)) if m[i][j])
        return g
    matcher = nx.algorithms.isomorphism.GraphMatcher(graph(a),graph(b))
    return [matcher.mapping[i] for i in range(len(a))] if matcher.is_isomorphic() else None


def analyze(a,b):
    validate(a); validate(b)
    print('\nInvariantlar:', 'O‘TDI' if invariants(a,b) else 'O‘TMADI')
    t = perf_counter(); passed = wl(a,b)
    print(f'1-WL: {"O‘TDI (isbot emas)" if passed else "O‘TMADI"} | {perf_counter()-t:.6f} s')
    results = []
    for name, fn in [('Brute Force',brute_force),('Backtracking',backtracking),('VF2',vf2)]:
        if name == 'Brute Force' and max(len(a),len(b)) > 8:
            print('Brute Force: BAJARILMADI (8 tugundan katta)'); continue
        t = perf_counter(); f = fn(a,b); elapsed = perf_counter()-t
        print(f'{name}: {"O‘TDI" if f is not None else "O‘TMADI"} | {elapsed:.6f} s | Moslik: {f}')
        results.append(f)
    if len({f is not None for f in results}) != 1:
        raise RuntimeError('Aniq algoritmlar natijalari zid!')
    f = results[-1]
    ok = verify(a,b,f)
    if f is not None and not ok:
        raise RuntimeError('Topilgan moslik noto‘g‘ri!')
    print('Yakuniy tekshiruv:', 'O‘TDI' if ok else 'BAJARILMADI (moslik topilmadi)')
    print('Natija:', 'IZOMORF — True' if ok else 'IZOMORF EMAS — False')
    return ok


def read_matrix(name):
    n = int(input(f'{name} tugunlar soni: '))
    if not 1 <= n <= 20:
        raise ValueError('1–20 tugun kiriting.')
    print(f'{n} ta qator kiriting, sonlarni bo‘sh joy bilan ajrating:')
    a = [list(map(int,input().split())) for _ in range(n)]
    validate(a)
    return a


if __name__ == '__main__':
    try:
        analyze(read_matrix('G1'),read_matrix('G2'))
    except (ValueError, EOFError) as e:
        print('Kiritish xatosi:',e)
    except ImportError:
        print('Avval pip install -r requirements.txt buyrug‘ini bajaring.')
