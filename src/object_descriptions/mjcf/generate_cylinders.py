import os
import xml.etree.ElementTree as ET
from copy import deepcopy
import shutil

GENERATED_PATH = './generated_cylinders/'

POSSIBLE_RADIUS = {
    'thin' : 0.01,
    'thick': 0.025,
    'GIRTHY'   : 0.033
}

POSSIBLE_LENGTH = {
    'short' : 0.02,
    'average' : 0.04,
    'long' : 0.06
}


POSSIBLE_REDS = [
    0.5,
    0.6,
    0.7
]

POSSIBLE_GREENS = [
    0.4,
    0.5,
    0.6
]

POSSIBLE_BLUES = [
    0.2,
    0.3,
    0.4
]

POSSIBLE_BARCODES = [1, 2, 3]

BARCODE_SHRINKAGE = 0.9


def generate_name(rad_desc, len_desc, r_id, g_id, b_id, barcode):
    if barcode == -1:
        return f'cylinder_{rad_desc}_{len_desc}_rgb{r_id}{g_id}{b_id}'

    return f'cylinder_{rad_desc}_{len_desc}_id{barcode}_rgb{r_id}{g_id}{b_id}'

def list_to_str(lst:list):
    result = ''
    for item in lst:
        result += str(item) + ' '

    result.rstrip()
    return result

def generate_xml(template:ET.ElementTree, name, radius, length, rgb, barcode_id):
    result = deepcopy(template)
    root = result.getroot()
    assert root is not None
    root.attrib['model'] = name

    # set barcode
    texture_asset = result.find('asset/texture')
    assert texture_asset is not None
    texture_asset.attrib['file'] = f'../assets/barcode{barcode_id}.png'

    # set pack name
    pack_body = result.find('worldbody/body')
    assert pack_body is not None
    pack_body.attrib['name'] = name

    geoms = pack_body.findall('geom')

    # set size
    pack_geom = geoms[0]
    assert pack_geom.attrib['name'] == 'cylinder_geom'
    pack_geom.attrib['size'] = list_to_str([radius, length])
    rgba = list(rgb) + [1]
    pack_geom.attrib['rgba'] = list_to_str(rgba)

    # set barcode size and position
    # bar_geom = geoms[1]
    # assert bar_geom.attrib['name'] == 'barcode_geom'
    # bar_geom.attrib['pos'] = f'0 0 {size[2]/9}' # DO NOT TOUCH 9. ITS GOOD
    # bar_size = [BARCODE_SHRINKAGE*dim for dim in size]
    # tmp = bar_size[0]
    # bar_size[0] = bar_size[1]
    # bar_size[1] = tmp
    # bar_geom.attrib['size'] = list_to_str(bar_size)

    with open(GENERATED_PATH+name+'.xml', 'wb') as out:
        print(f'saving to {GENERATED_PATH+name}.xml')
        result.write(out)

def main():
    try:
        shutil.rmtree(GENERATED_PATH)
    except FileNotFoundError:
        pass
    os.mkdir(GENERATED_PATH)
    # load template
    template = ET.parse('./template_cylinder.xml')
    assert template is not None
    for rad_desc, radius in POSSIBLE_RADIUS.items():
        for len_desc, length in POSSIBLE_LENGTH.items():
            for r_id, r_val in enumerate(POSSIBLE_REDS):
                for g_id, g_val in enumerate(POSSIBLE_GREENS):
                    for b_id, b_val in enumerate(POSSIBLE_BLUES):
                        # for barcode in POSSIBLE_BARCODES:
                        name = generate_name(rad_desc, len_desc, r_id, g_id, b_id, -1)
                        generate_xml(template, name, radius, length, [r_val, g_val, b_val], 1)




if __name__ == "__main__":
    main()
