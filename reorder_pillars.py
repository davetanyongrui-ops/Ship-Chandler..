import re

def reorder_index():
    with open('index.html', 'r') as f:
        content = f.read()

    # The cards are inside <div class="flex flex-wrap justify-center gap-6 md:gap-8"> ... </div>
    # I can just use string replacements to swap them around.
    
    # It's better to just extract the 5 cards.
    # But since it's HTML, doing it manually via regex might be brittle.
    pass

