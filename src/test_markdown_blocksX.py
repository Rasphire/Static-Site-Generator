from markdown_blocks import markdown_to_blocks, block_to_block_type

with open("content/index.md") as f:
    md = f.read()

blocks = markdown_to_blocks(md)
for block in blocks:
    if block.startswith(">") or '"I am in fact' in block:
        print("BLOCK:", repr(block))
        print("TYPE:", block_to_block_type(block))
        print("---")
