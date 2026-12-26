"""Props for a place, made once in M23 and used again: mats(S3) = gold, wood, string and feather materials; fish(S3, gold, L) a golden fish; disc(S3, gold) the golden target;
stand(S3, x, y, z, turn, bow) the great bow lying in two forked rests with five arrows in a golden quiver. S3 = the module sets3, bow = bow3.Bow(...). Used in m23.py props_of()."""
def mats(S3): g = S3.mat('pgold', '#d9a03c', .22, 1.0); return g, S3.mat('pwood', '#3a1a0b', .4), S3.mat('pstr', '#efe6cc', .6), S3.mat('pvane', '#f1ead9', .8), S3.mat('pvane2', '#a5151e', .7)
def fish(S3, g, L=.62):   # a golden fish made of the lathe's ellipses: body, tail, fins, eye
    n = set(S3.bpy.data.objects); m = S3.math; P = S3.P; V = []; N = 40; K = 20
    for i in range(N + 1): u = i / N; h = .30 * L * (m.sin(m.pi * min(1, u ** .72)) ** .85) * (1 - .10 * u) + .018 * L; V += [(h * .48 * m.cos(a), (u - .5) * L, h * .62 * m.sin(a)) for a in (j / K * m.tau for j in range(K))]
    P.add('fish', V, [[K * i + j, K * i + (j + 1) % K, K * (i + 1) + (j + 1) % K, K * (i + 1) + j] for i in range(N) for j in range(K)], g, True); y = .47 * L
    P.add('fish', [(0, y, 0), (.006, y + .30 * L, .24 * L), (0, y + .17 * L, 0), (-.006, y + .30 * L, -.24 * L)], [[0, 1, 2], [0, 2, 3]], g, False); P.add('fish', [(0, -.18 * L, .17 * L), (0, .02 * L, .34 * L), (0, .22 * L, .24 * L), (0, .20 * L, .12 * L)], [[0, 1, 2, 3]], g, False); P.add('fish', [(0, -.06 * L, -.17 * L), (0, .10 * L, -.30 * L), (0, .12 * L, -.15 * L)], [[0, 1, 2]], g, False)
    e = S3.mat('fisheye', '#140a06', .1)
    for q in (-1, 1): o = P.lathe('fish', (0, 0, 0), [(-.03 * L, 0), (0, .030 * L), (.012 * L, .018 * L), (.016 * L, 0)], e, 20); o.data.transform(S3.Matrix.Translation((q * .072 * L, -.36 * L, .035 * L)) @ S3.Matrix.Rotation(q * m.pi / 2, 4, 'Y'))
    return [o for o in S3.bpy.data.objects if o not in n]
def disc(S3, g): return S3.P.lathe('goldisc', (0, 0, 0), [(-.03, 0), (-.03, .06), (-.02, .09), (-.02, .20), (-.035, .23), (-.02, .26), (-.02, .33), (0, .345), (.02, .33), (.02, 0)], g, 64)
def stand(S3, x, y, z, turn, B, pot=(.0, -.30)):   # the great bow lying in two forked rests, five arrows before it
    import bow3; g, w = mats(S3)[:2]; M = S3.Matrix; T = M.Translation((x, y, 0)) @ M.Rotation(S3.math.radians(turn), 4, 'Z')
    for q in (-1, 1):
        for pr, mm in (([(0, .13), (.03, .13), (.05, .05), (z - .10, .032), (z - .06, .055), (z - .02, .030)], g),): o = S3.P.lathe('rest', (0, 0, 0), pr, mm, 24); o.matrix_world = T @ M.Translation((q * .42, 0, 0))
        for e in (-1, 1): o = S3.P.lathe('rest', (0, 0, 0), [(0, .014), (.13, .010), (.14, .016), (.155, 0)], g, 14); o.matrix_world = T @ M.Translation((q * .42, 0, z - .04)) @ M.Rotation(e * .45, 4, 'X')
    B.show(True, True); B.pose(T @ M.Translation((0, 0, z + .02)) @ M.Rotation(S3.math.pi / 2, 4, 'Y') @ M.Rotation(-S3.math.pi / 2, 4, 'Z'), arrows=1); B.str.hide_render = True   # not strung: that is what nobody could do
    q = T @ M.Translation((pot[0], pot[1], 0)); o = S3.P.lathe('pot', (0, 0, 0), [(0, 0), (0, .10), (.04, .11), (.08, .05), (.14, .045), (.22, .075), (.46, .088), (.49, .10), (.51, .10), (.50, .08), (.30, .07), (.30, 0)], g, 40); o.matrix_world = q   # the five arrows, points down, in a golden quiver
    for j, A in enumerate(B.arrows): a = j / 5 * S3.math.tau; R = q @ M.Rotation(a, 4, 'Z') @ M.Translation((.045, 0, .30)) @ M.Rotation(.10, 4, 'Y') @ M.Rotation(-S3.math.pi / 2, 4, 'X') @ M.Translation((0, -bow3.SHAFT, 0)); [setattr(k, 'matrix_world', R) for k in A]
