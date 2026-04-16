def clean_database(record_ids):
    # FIX 1: Iterate backwards to safely remove items
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids


# Alternative FIX 2: Create a new list (immutable approach)
def clean_database_new(record_ids):
    return [record_id for record_id in record_ids if record_id % 2 == 0]


# Test Case
data = [1, 3, 4, 6, 7, 9, 10]

cleaned = clean_database(data.copy())
print(f"Final List (Fix 1): {cleaned}")

cleaned_new = clean_database_new(data)
print(f"Final List (Fix 2): {cleaned_new}")


"""
==================== TASK 2: EXPLANATION ====================

1. OBSERVATION:
The first skip happens at index 1.

Step-by-step:
Original list: [1, 3, 4, 6, 7, 9, 10]

- Iteration starts:
  i = 0 → value = 1 → removed
  List becomes: [3, 4, 6, 7, 9, 10]

- Next iteration:
  i = 1 → value = 4

Notice:
The value "3" shifted from index 1 → index 0,
but the loop moved forward to index 1,
so "3" was skipped entirely.

------------------------------------------------------------

2. WHY:
When you remove an element from a list while iterating forward:

- All elements to the right shift left by 1 position.
- But the loop index still moves forward.

This causes:
The next element after a removal gets skipped because
it moves into the current index, but the loop jumps ahead.

So the pointer becomes "blind" to the shifted element.

------------------------------------------------------------

3. FIXES:

FIX 1 (Modify Original List - Reverse Loop):
Loop from the end → beginning.

Why it works:
Removing elements from the end does NOT affect the indices
of elements you have not visited yet.

------------------------------------------------------------

FIX 2 (Immutable Approach - New List):
Create a new filtered list using list comprehension:

    [record_id for record_id in record_ids if record_id % 2 == 0]

Why it works:
- You never modify the original list during iteration.
- You build a clean list safely.

------------------------------------------------------------

EXPECTED OUTPUT:
[4, 6, 10]


"""