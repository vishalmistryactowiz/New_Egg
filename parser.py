from lxml import html
import json
from x_paths import PATHS


def read_data(file):
    with open(file, "r", encoding="utf-8") as f:
        tree = html.fromstring(f.read())
        return tree


def parser(data):
    store_list = []
    category = data.xpath(PATHS["main_category_xpath"])

    for i in category:
        cat = {}
        cat["Cateory_name"] = i.xpath(PATHS["category_name_xpath"])
        cat["Cateory_url"] = i.xpath(PATHS["category_url_xpath"])

        count = i.xpath(PATHS["category_count_path"])
        clean_count = count.replace("(", "").replace(")", "").replace(",", "")
        cat["Cateory_count"] = int(clean_count) if clean_count else None

        store_list.append(cat)

    return store_list

def write_data(store_data):
    with open("BK.json", "w", encoding="utf-8") as f:
        json.dump(store_data, f, indent=4, ensure_ascii=False)