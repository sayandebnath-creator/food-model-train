from bing_image_downloader import downloader

classes = [
    "pizza food","burger food","rice dish","dosa food","pasta dish",
    # "salad food","sandwich food","sushi food","steak food","soup food",
    # "french fries","cake dessert","ice cream dessert","noodles food",
    # "curry food","taco food","burrito food","pancake breakfast",
    # "waffle breakfast","smoothie drink","coffee drink","tea drink",
    # "juice drink","soda drink","water glass"
]

for food in classes:
    downloader.download(
        food,
        limit=100,          # images per class
        output_dir="dataset/images",
        adult_filter_off=True,
        force_replace=False,
        timeout=60
    )
