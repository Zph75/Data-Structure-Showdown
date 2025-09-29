"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    seen = set()
    for product_id in product_ids:  
        if product_id in seen:
            return True
        seen.add(product_id)
    return False     
# I used a set for this question due to its effectivness and speed when adding, removing or checking values.
# Sets use hash tables to indetify exactly where values are making the operation of them extremely quick, but in turn lack order.


"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""
from collections import deque

class TaskQueue:
    def __init__(self):
        self.queue = deque()

    def add_task(self, task):
        self.append(task)

    def remove_oldest_task(self):
        if not self.queue:
            return None
        return self.queue.popleft()
# I used a Queue (specifically a double-ended queue) for this problem because it allows values to both be added to the back of the queue and removed from the front.
# The deque uses the append() and popleft() commands to quickly add and remove tasks.

"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.unique_values = set()

    def add(self, value):
        self.unique_values.add(value)

    def get_unique_count(self):
        return len(self.unique_values)
# I once again used a set for its speed, specifically when identifyinge how many different values appear.
# Like before hash tables are used for and the operation is very quick.