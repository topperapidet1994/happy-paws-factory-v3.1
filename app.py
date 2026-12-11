def draw_orange_icon():
    image = new_icon_canvas()
    draw = ImageDraw.Draw(image)

    draw.ellipse(
        (105, 130, 495, 530),
        fill=WHITE,
        outline=BLACK,
        width=ICON_LINE,
    )
    draw.line(
        (300, 140, 320, 65),
        fill=BLACK,
        width=ICON_LINE,
    )
    draw.ellipse(
        (315, 50, 475, 135),
        fill=WHITE,
        outline=BLACK,
        width=ICON_LINE,
    )
    eye(draw, 235, 320, 12)
    eye(draw, 365, 320, 12)
    smile(draw, (255, 320, 345, 400))
    return image


def draw_strawberry_icon():
    image = new_icon_canvas()
    draw = ImageDraw.Draw(image)

    draw.polygon(
        [
            (145, 155),
            (455, 155),
            (410, 350),
            (300, 545),
            (190, 350),
        ],
        fill=WHITE,
    )
    draw.line(
        [
            (145, 155),
            (455, 155),
            (410, 350),
            (300, 545),
            (190, 350),
            (145, 155),
        ],
        fill=BLACK,
        width=ICON_LINE,
        joint="curve",
    )
    return image


def draw_pear_icon():
    image = new_icon_canvas()
    draw = ImageDraw.Draw(image)

    draw.line(
        (305, 140, 325, 55),
        fill=BLACK,
        width=ICON_LINE,
    )
    draw.ellipse(
        (320, 55, 470, 135),
        fill=WHITE,
        outline=BLACK,
        width=ICON_LINE,
    )
    draw.ellipse(
        (205, 115, 395, 340),
        fill=WHITE,
        outline=BLACK,
        width=ICON_LINE,
    )
    draw.ellipse(
        (110, 265, 490, 535),
        fill=WHITE,
        outline=BLACK,
        width=ICON_LINE,
    )
    draw.ellipse(
        (180, 220, 420, 410),
        fill=WHITE,
    )
    eye(draw, 240, 350, 11)
    eye(draw, 360, 350, 11)
    smile(draw, (260, 350, 340, 420))
    return image


def draw_pencil_icon():
    image = new_icon_canvas()
    draw = ImageDraw.Draw(image)

    body = [
        (100, 420),
        (370, 150),
        (465, 245),
        (195, 515),
    ]
    draw.polygon(
        body,
        fill=WHITE,
        outline=BLACK,
    )
    draw.line(
        body + [body[0]],
        fill=BLACK,
        width=ICON_LINE,
        joint="curve",
    )
    return image


def draw_book_icon():
    image = new_icon_canvas()
    draw = ImageDraw.Draw(image)

    draw.polygon(
        [
            (70, 130),
            (290, 175),
            (290, 510),
            (70, 465),
        ],
        fill=WHITE,
    )
    draw.line(
        [
            (70, 130),
            (290, 175),
            (290, 510),
            (70, 465),
            (70, 130),
        ],
        fill=BLACK,
        width=ICON_LINE,
        joint="curve",
    )
    draw.polygon(
        [
            (290, 175),
            (530, 130),
            (530, 465),
            (290, 510),
        ],
        fill=WHITE,
    )
    draw.line(
        [
            (290, 175),
            (530, 130),
            (530, 465),
            (290, 510),
            (290, 175),
        ],
