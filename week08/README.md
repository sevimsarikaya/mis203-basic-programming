## Week 08

* **AI Tool Used:** Google Gemini and Claude
* **Prompt Used:** "Help me write the Python code for the Campus Cafe Order Desk assignment using three files (cafe.py, storage.py, main.py) with simple syntax so I can understand every line."
* **What did you change?** I fixed a missing `self` parameter in `MenuItem.__init__` in `cafe.py` after getting a `TypeError` on the first run. I also adjusted the output formatting to match the assignment examples.
* **Tests:**
  1. **Discount boundary (300 TRY):** Ordered items with a `300.00 TRY` subtotal and got a `30.00 TRY` (10%) discount; ordered items under `300.00 TRY` (`190.00 TRY`) and got `0.00 TRY` discount.
  2. **Invalid input & stock check:** Entered `abc` for quantity and ordered more than the available stock; the program printed warning messages and did not crash.
  3. **Persistence:** Closed and restarted `main.py`, then ran `history` and `report`; all previous orders and updated stock numbers remained saved.
* **Why three files?** `cafe.py` contains the classes and business rules, `storage.py` handles reading and writing text files, and `main.py` manages the menu loop and user inputs. Using three files is better than one long file because each file has a clear job, making the code easier to read, test, and fix.