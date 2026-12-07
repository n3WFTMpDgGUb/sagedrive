# From Google AI, 30 Oct 2026.
# Minor tweaks by mjs.

import os

# Define the root target directory
root_dir = os.path.normpath("../vita")


def build_directory_index(current_dir, is_root=False):
    # 1. Build the links array
    links_html = []
    
    # Add parent directory link if we are inside a subdirectory
    if not is_root:
        links_html.append('    <li><a href="../">[Parent Directory]</a></li><br>')

    # 2. Scan the current folder
    for item in sorted(os.listdir(current_dir)):
        # Skip hidden system files and index.html itself
        if item.startswith('.') or item == 'index.html':
            continue
            
        full_path = os.path.join(current_dir, item)
        is_dir = os.path.isdir(full_path)
        
        # Format folders with a trailing slash
        if is_dir:
            links_html.append(f'    <li><a href="{item}/">{item}/</a></li>')
            # Recursively build the index inside the subdirectory
            build_directory_index(full_path, is_root=False)
        else:
            links_html.append(f'    <li><a href="{item}">{item}</a></li>')

    # Calculate current path heading
    relative_path = os.path.relpath(current_dir, os.path.dirname(root_dir)).replace('\\', '/')

    # 3. Create the pure, stylesheet-free HTML output
    html_content = \
f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Index of /{relative_path}</title>
</head>
<body style="font-family: monospace;">
    <h1>Index of /{relative_path}</h1>
    <ul>
{"\n".join(links_html)}
    </ul>
</body>
</html>"""


    # 4. Write the file 
    with open(os.path.join(current_dir, 'index.html'), 'w') as html_file:
        html_file.write(html_content)

# Start processing from the root /vita directory
build_directory_index(root_dir, is_root=True)

print("Done")
