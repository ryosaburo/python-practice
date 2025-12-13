g = 30
s = 0
while s < g:
    import random
    d = random.randint(1, 6)
    print(f"{d}の目が出た")
    s += d
    if s > g:
        s = g - (s - g)
        print(f"ゴールを超えたので、{s}に戻る")
    else:
        print(f"{s}マスに進む")
        if s == g:
            print("ゴール！")
            print("ゲーム終了")
            break
        if d == 6:
            print("もう一度")
            continue