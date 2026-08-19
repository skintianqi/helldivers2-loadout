try:
    import cairosvg
    print('cairosvg OK')
except:
    print('cairosvg not available')

try:
    from wand.image import Image
    print('wand OK')
except:
    print('wand not available')

try:
    import svglib.svglib
    print('svglib OK')
except:
    print('svglib not available')