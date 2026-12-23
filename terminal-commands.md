# Terminal and Python Notes

Basic PowerShell and Python commands I used while learning Python.

## PowerShell commands

### `cd`

Changes to the specified directory.

```powershell
cd folder_name
```

### `cd \`

Changes to the root directory of the current drive on Windows.

```powershell
cd \
```

To move up one directory:

```powershell
cd ..
```

### `mkdir`

Creates a new directory.

```powershell
mkdir folder_name
```

### `ls`

Lists files and directories in the current directory.

```powershell
ls
```

### `cls`

Clears the terminal screen.

```powershell
cls
```

### `clear`

Also clears the terminal screen.

```powershell
clear
```

### `del`

Deletes a file.

```powershell
del file.py
```

### `rmdir`

Removes a directory.

```powershell
rmdir folder_name
```

### `code .`

Opens the current directory in Visual Studio Code, if the `code` command is available.

```powershell
code .
```

### `New-Item`

Creates a new empty file in PowerShell.

```powershell
New-Item -ItemType File -Path app.py
```

The original course notes also used output redirection, which can create a file if it does not exist, but may write a line break rather than a truly empty file:

```powershell
echo $null >> app.py
```

## Python commands

### `python`

Starts the Python interpreter.

```powershell
python
```

To run a Python script:

```powershell
python app.py
```

### `py`

Uses the Python Launcher on Windows, if installed.

```powershell
py app.py
```

To check the Python version:

```powershell
python --version
```

Or:

```powershell
py --version
```

## Python data types

### `int`

Represents whole numbers.

```python
age = 20
number = 100
```

### `float`

Represents floating-point numbers.

```python
price = 19.99
number = 2.5
```

### `str`

Represents text.

```python
name = "Hamza"
```

### `bool`

Represents either `True` or `False`.

```python
is_student = True
is_admin = False
```

## `type()`

Returns the type of an object.

```python
x = 10

print(type(x))
```

Output:

```text
<class 'int'>
```

Example:

```python
x = 10
y = 10.5
name = "Hamza"
is_student = True

print(type(x))
print(type(y))
print(type(name))
print(type(is_student))
```

## Arithmetic operators

| Operator | Operation | Example |
| --- | --- | --- |
| `+` | Addition | `10 + 5` |
| `-` | Subtraction | `10 - 5` |
| `*` | Multiplication | `10 * 5` |
| `/` | Division | `10 / 5` |
| `**` | Exponentiation | `2 ** 3` |
| `//` | Floor division | `10 // 3` |
| `%` | Modulo | `10 % 3` |

Example:

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** b)
print(a // b)
print(a % b)
```

## Comments

The `#` character starts a comment in Python. Comments are not executed by the interpreter.

```python
# This is a comment.

name = "Hamza"  # This is also a comment.
```

Comments explain code and improve readability.
