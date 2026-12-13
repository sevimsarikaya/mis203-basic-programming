# mis203-basic-programming 

* **Name:** Sevim Sarıkaya
* **Student Number:** [2404109006]
* **Department:** Management Information Systems
* **Course Name:** MIS203 Basic Programming

---

### AI Usage Information / week01
* **AI Tool Used:** Gemini
* **Prompt Used:** "Write a simple Python program that asks the user for their Name, Department, Age, and Career Goal, then prints a formatted Student Profile."
* **What did you change?:** I reviewed the generated code and verified that the output structure matched the required assignment format.

---

## Week 02

* **AI Tool Used:** Gemini
* **Prompt Used:** "Create a Python program using while True, break, and continue to calculate student letter grades and average scores."
* **What did you change?:** I made the code simpler by using float conversion instead of try-except blocks, and I checked that the output matches the assignment requirements.
* **What does break do in your program?:** The break statement stops the infinite loop immediately when the user enters 'q' for the student name.

---

## Week 03
* **AI Tool Used:** Gemini
* **Prompt Used:** "Write a Python program for a cinema ticket office simulation that validates user inputs (age, day, student status) in a loop, applies conditional discount logic based on strict rule priorities, and prints formatted receipts and sales summaries."
* **What did you change?:** "I simplified the code structure to match class topics, added strict input validation to handle invalid entries, and verified that all outputs match the assignment format exactly." 
* **Tests:**
    1. 'Ali, 30, weekend, no' -> 'Ali: 250.00 TRY (Standard)'
    2. 'Can, 5, WEEKEND, no, -> 'Can: 0.00 TRY (Free)'
    3. 'Mert, 9, weekday, yes -> 'Deniz: 120.00 TRY (Child)'
* **Why does the order of the rules matter?:** "Python checks conditions from top to bottom and applies the first match. If the Student rule came before the Child rule, a 10-year-old student would get a 30% student discount instead of the higher 40% Child discount."

---

## Week 04 - Surprise Assignment

* **AI Tool Used:** Gemini
* **Prompt Used:** "Create a simple Python coffee program that matches coffee choices with popular songs, checks user input with a while loop, uses math and random libraries, and prints a simple receipt."
* **What did you change?:** I simplified the code to fit our class topics. I removed complex error blocks, added B1-level English comments, replaced date formatting with the math library, and added matching songs for each coffee type's mood.
* **Libraries Used:** 
  1. `random`: I used `random.choice()` to pick a random song from the coffee's song list.
  2. `math`: I used `math.ceil()` to round up the total price to a whole number.
* **Tests:**
  1. Ceylin, Choice 1 (Espresso), 1 cup -> Total: 100 TRY | Song: Dua Lipa - Training Session | Note: Enjoy your day!
  2. Mert, Choice 8 (Invalid) -> Choice 2 (Latte), 1 cup -> Warning shown, then Total: 180 TRY | Song: Coldplay - Yellow | Note: Enjoy your day!
  3. Sevda, Choice 3 (Filter Coffee), 2 cups -> Total: 200 TRY | Song: Imagine Dragons - Believer | Note: High caffeine alert! Drink water too.
* **Why did we use a while loop?:** We used the while loop to check the user's choice. If the user types a number outside 1-4, the program asks again until they enter a valid option. This stops the program from crashing.

---

## Week 08 - Campus Cafe Order Desk

* **AI Tool Used:** Google Gemini and Claude
* **Prompt Used:** "Help me write the Python code for the Campus Cafe Order Desk assignment using three files (cafe.py, storage.py, main.py) with simple syntax so I can understand every line."
* **What did you change?** I fixed a missing `self` parameter in `MenuItem.__init__` in `cafe.py` after getting a `TypeError` on the first run. I also adjusted the output formatting to match the assignment examples.
* **Tests:**
  1. **Discount boundary (300 TRY):** Ordered items with a `300.00 TRY` subtotal and got a `30.00 TRY` (10%) discount; ordered items under `300.00 TRY` (`190.00 TRY`) and got `0.00 TRY` discount.
  2. **Invalid input & stock check:** Entered `abc` for quantity and ordered more than the available stock; the program printed warning messages and did not crash.
  3. **Persistence:** Closed and restarted `main.py`, then ran `history` and `report`; all previous orders and updated stock numbers remained saved.
* **Why three files?** `cafe.py` contains the classes and business rules, `storage.py` handles reading and writing text files, and `main.py` manages the menu loop and user inputs. Using three files is better than one long file because each file has a clear job, making the code easier to read, test, and fix.