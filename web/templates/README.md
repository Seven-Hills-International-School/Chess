# Chess HTML template

## 1. How to run (start here)

Press Windows + R, type `cmd`, press Enter. Enter the project folder (adjust the path if you copied it to your own computer):

```bat
cd /d "C:\Users\Dragos\Desktop\code\chess\web"
python --version
```

The tested workstation uses Python **3.14.0 (64-bit)**. Install Python and enable Add Python to PATH if the command is missing. If necessary use `py -3.14` instead of `python` throughout.

Install the tested library versions once, if missing:

```bat
python -m pip install Flask==3.1.3 python-chess==1.999 chess==1.11.2
```

If other projects need incompatible packages, create a separate environment first with `python -m venv .venv` and activate it with `.venv\Scripts\activate.bat`. NumPy 2.5.5 can conflict with older OpenCV; these examples do not use OpenCV.

```bat
python app.py
```

Open http://127.0.0.1:5001. Although this README is inside templates, run the server from its parent web folder.

Stop a running server or animation with Ctrl+C. Run a file with `python filename.py`, not `python -m filename.py`.

## 2. What index.html does

HTML describes the visible structure, CSS controls appearance and Jinja inserts values supplied by Python. The browser receives ordinary rendered HTML, not Python code.

## 3. Template walkthrough

### Document and styles

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Chess</title>
<style>
```

**Line by line** (numbering within this snippet):

1. Declares modern HTML.
2. Starts the document and identifies English.
3. Starts the metadata section.
4. Selects UTF-8 so chess symbols work.
5. Sets the browser tab title.
6. Starts CSS rules. The closing style and head tags end those sections.

### CSS rules

```css
body { font: 16px system-ui; background: #e8e5dc; max-width: 560px; margin: 24px auto; padding: 12px; }
table { border-collapse: collapse; width: 100%; max-width: 480px; table-layout: fixed; }
td { text-align: center; font: 42px "Segoe UI Symbol", serif; height: 54px; }
td.light { background: #f0d9b5; } td.dark { background: #b58863; }
input, button { font: inherit; padding: 8px; margin: 4px; }
```

**Line by line** (numbering within this snippet):

1. Styles and centres the page with a maximum width and padding.
2. Makes the chess table fill its available space with equal-width columns.
3. Centres pieces, sets symbol font and square height.
4. Defines light and dark square colours.
5. Styles form controls consistently.

### Create the board

```html
<h1>Chess</h1>
<p>{{ turn }} to move | Result: {{ result }}</p>
<table>
{% for row in rows %}
{% set r = loop.index0 %}
<tr><th>{{ 8-r }}</th>
{% for piece in row %}
<td class="{{ 'light' if (r + loop.index0) % 2 == 0 else 'dark' }}">{{ piece }}</td>
{% endfor %}
</tr>
{% endfor %}
<tr><th></th>{% for letter in "abcdefgh" %}<th>{{ letter }}</th>{% endfor %}</tr>
</table>
```

**Line by line** (numbering within this snippet):

1. Displays the main heading.
2. Jinja inserts the turn and game result from Python.
3. Starts the HTML table.
4. Repeats the row markup for each list received from Python.
5. Stores the zero-based outer-loop row index.
6. Starts a row with a rank label (8 to 1).
7. Loops through the eight pieces in that row.
8. Sets the colour using row+column parity and displays the symbol. Even squares are light, odd squares dark.
9. Ends the inner loop.
10. Closes this row.
11. Ends the outer loop.
12. Adds an empty corner and column headings a to h.
13. Closes the table.

### Submit a move

```html
<form method="post">
<input name="move" placeholder="e2e4" maxlength="5" autocomplete="off">
<button>Move</button>
<button name="reset" value="1">Reset</button>
</form>
<p>{{ message }}</p>
<p>Enter moves as start and end squares, e.g. e2e4. For promotion use e7e8q.</p>
</body></html>
```

**Line by line** (numbering within this snippet):

1. Creates a form that sends a POST request to the current page.
2. Creates an input named move; allows at most five characters and disables autocomplete.
3. Submits the move form.
4. Submits the same form with a reset field so Python can distinguish the action.
5. Closes the form.
6. Displays the error message, if any.
7. Provides move notation instructions.
8. Closes the body and document.

## 4. Experiment

Change the two square colours and the page title. Restart or refresh as appropriate. These edits change presentation, not legal chess moves.
