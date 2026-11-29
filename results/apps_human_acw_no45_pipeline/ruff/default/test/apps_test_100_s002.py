from itertools import chain
# To draw square: if point isn't 'w', draw '+'


def draw_square(scr, square_a, ymin, xmin):
    for i in range(square_a + 1):
        if scr[ymin][xmin + i] != "w":
            scr[ymin] = scr[ymin][: xmin + i] + "+" + scr[ymin][xmin + i + 1 :]
        if scr[square_a + ymin][xmin + i] != "w":
            scr[square_a + ymin] = (
                scr[square_a + ymin][: xmin + i]
                + "+"
                + scr[square_a + ymin][xmin + i + 1 :]
            )
        if scr[i + ymin][xmin] != "w":
            scr[i + ymin] = scr[i + ymin][:xmin] + "+" + scr[i + ymin][xmin + 1 :]
        if scr[i + ymin][xmin + square_a] != "w":
            scr[i + ymin] = (
                scr[i + ymin][: xmin + square_a]
                + "+"
                + scr[i + ymin][xmin + square_a + 1 :]
            )
    return scr


# To find the side length of a square, and if there is some point beside the edge of a square it'll print '-1'


def find_a(pixel, y, x):
    ymax = xmax = 0
    ymin = y
    xmin = x
    ymaxl = []
    yminl = []
    xmaxl = []
    xminl = []
    count_pixel = len(pixel) // 2
    for i in range(count_pixel):
        ymax = max(ymax, pixel[i * 2])
        ymin = min(ymin, pixel[i * 2])
        xmax = max(xmax, pixel[i * 2 + 1])
        xmin = min(xmin, pixel[i * 2 + 1])
    for i in range(count_pixel):
        f = True
        if pixel[i * 2] == ymax:
            f = False
            ymaxl.extend((pixel[i * 2], pixel[i * 2 + 1]))
        if pixel[i * 2] == ymin:
            f = False
            yminl.append(pixel[i * 2])
            yminl.append(pixel[i * 2 + 1])
        if pixel[i * 2 + 1] == xmax:
            f = False
            xmaxl.append(pixel[i * 2])
            xmaxl.append(pixel[i * 2 + 1])
        if pixel[i * 2 + 1] == xmin:
            f = False
            xminl.append(pixel[i * 2])
            xminl.append(pixel[i * 2 + 1])
        # if some point beside the edge of a square: like the 'x'
        # 5 7
        # .......
        # .+++...
        # .+x+...
        # .www...
        # .......
        if f:
            print("-1")
            return
    return ymax, ymin, xmax, xmin, ymaxl, yminl, xmaxl, xminl


def main():
    y, x = list(map(int, input().split()))
    scr = []
    for i in range(y):
        scr.append(input())
    pixel = []
    # To collect the point info
    for i in range(y):
        for j in range(x):
            if scr[i][j] == "w":
                pixel.extend((i, j))
    ymax, ymin, xmax, xmin, ymaxl, yminl, xmaxl, xminl = find_a(pixel, y, x)
    count_ymax = len(ymaxl) / 2
    count_ymin = len(yminl) / 2
    count_xmax = len(xmaxl) / 2
    count_xmin = len(xminl) / 2
    countx_ymax = ymaxl[1::2].count(xmax) + ymaxl[1::2].count(xmin)
    countx_ymin = yminl[1::2].count(xmax) + yminl[1::2].count(xmin)
    county_xmax = xmaxl[::2].count(ymin) + xmaxl[::2].count(ymax)
    county_xmin = xminl[::2].count(ymin) + xminl[::2].count(ymax)
    # print('ymax:%d,ymin:%d,xmax:%d,xmin:%d'%(ymax,ymin,xmax,xmin))
    # print(f'ymaxl:\n{ymaxl}\nyminl:\n{yminl}\nxmaxl:\n{xmaxl}\nxminl:\n{xminl}\ncounty_xmax:{county_xmax}\ncounty_xmin:{county_xmin}\ncountx_ymax:{countx_ymax}\ncountx_ymin:{countx_ymin}')
    # There are three conditions:
    # 1.height > width  2.height < width    3.height == width
    # eg: 1.height > width:
    # so square_a = height
    if ymax - ymin > xmax - xmin:
        square_a = ymax - ymin
        # if the point form a rectangle:
        # 5 7
        # .......
        # .ww....
        # .wx....
        # .ww....
        # .......
        # or
        # 5 7
        # .......
        # .w.....
        # .w.....
        # .w.....
        # .......
        if count_xmax > county_xmax and county_xmin < count_xmin:
            # 5 7
            # .......
            # .w++...
            # .w.+...
            # .w++...
            # .......
            if xmax == xmin and xmin + square_a < x:
                xmax = xmin + square_a
            elif xmax == xmin and 0 <= xmax - square_a:
                xmin = xmax - square_a
            else:
                print("-1")
                return
        elif count_xmax > county_xmax and county_xmin == count_xmin:
            xmin = xmax - square_a
            if xmin < 0:
                print("-1")
                return
        elif county_xmax == count_xmax and county_xmin < count_xmin:
            xmax = xmin + square_a
            if xmax >= x:
                print("-1")
                return
        elif county_xmax == count_xmax and county_xmin == count_xmin:
            if square_a < x:
                if xmin + square_a < x:
                    xmax = xmin + square_a
                elif 0 <= xmax - square_a:
                    xmin = xmax - square_a
                # sp:
                # 5 5
                # .w...
                # .....
                # .....
                # .....
                # ..w..
                else:
                    xmin = 0
                    xmax = xmin + square_a
            else:
                print("-1")
                return
    elif ymax - ymin < xmax - xmin:
        square_a = xmax - xmin
        if count_ymax > countx_ymax and countx_ymin < count_ymin:
            if ymax == ymin and square_a + ymin < y:
                ymax = square_a + ymin
            elif ymax == ymin and ymax - square_a >= 0:
                ymin = ymax - square_a
            else:
                print("-1")
                return
        elif count_ymax > countx_ymax and countx_ymin == count_ymin:
            ymin = ymax - square_a
            if 0 > ymin:
                print("-1")
                return
        elif countx_ymax == count_ymax and countx_ymin < count_ymin:
            ymax = square_a + ymin
            if y <= ymax:
                print("-1")
                return
        elif countx_ymax == count_ymax and countx_ymin == count_ymin:
            if square_a < y:
                if square_a + ymin < y:
                    ymax = square_a + ymin
                elif ymax - square_a >= 0:
                    ymin = ymax - square_a
                else:
                    ymin = 0
                    ymax = square_a + ymin
            else:
                print("-1")
                return
    elif ymax - ymin == xmax - xmin:
        square_a = xmax - xmin
    # print('ymax:%d,ymin:%d,xmax:%d,xmin:%d,a:%d'%(ymax,ymin,xmax,xmin,square_a))
    scr = draw_square(scr, square_a, ymin, xmin)
    for i in range(y):
        print(scr[i])


def __starting_point():
    main()
    # while True:
    #    main()


__starting_point()
