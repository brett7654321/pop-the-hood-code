# Machine Learning: Pop the Hood for Beginners

These are the programs from all three books in the series:

* **[Book 1: Supervised Learning](book1/README.md)**
* **[Book 2: Unsupervised & Reward-Based Learning](book2/README.md)**
* **[Book 3: Neural Networks](book3/README.md)**

Each book has its own folder, and each chapter has a folder inside that.
The solutions to the practice laps are in the chapter folders, too.

## Start here

1. Follow the setup steps at the front of your book.
2. Open a terminal in your book's folder, and turn on your `garage`.
3. Install the tools and check them:

```bash
python -m pip install -r requirements.txt
python check_setup.py
```

4. Go into a chapter's folder and run a program:

```bash
cd chapter1
python first_ai.py
```

(That one is from Book 1. Each book's README lists its programs in order.)

## If something goes wrong

* **"No such file" or "File not found":** a program needs a file that
  another one makes. Run the chapter's programs in the order listed. The
  ones whose names start with `make_` or `get_` usually come first.
* **"No module named ...":** run the program from inside its chapter's
  folder, with your `garage` turned on.
* **Your numbers are a little different from the book's:** that's normal.
  Newer versions and different computers round off differently.

Each chapter also has a section called "When It Won't Start."

## Please remember

These programs are for learning. Most of the data is made up. Don't use them
to buy a car, make a medical decision, or drive anything real.

## License

You may use, change, and share this code under the
[MIT License](LICENSE). It covers the code, not the books.
