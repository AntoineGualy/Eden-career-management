## December 30, 2026 – Mocking User Input

**Function:** `update_application()`  
**Test file:** `test_applications.py`

### Bug 1: AttributeError

**Error:** `'int' object has no attribute 'isdigit'`

**Cause:** Passed an integer into a mocked `input()` instead of a string.

**Solution:**
```python
# Incorrect
side_effect=["Google", 1]

# Correct
side_effect=["Google", "1"]
```

**Lesson:** Python's `input()` always returns a string. Mocked inputs should replicate this behavior, even for numeric values.





### Bug 2: StopIteration

**Error:** `StopIteration`

**Cause:** The function executed more `input()` calls than there were values in `side_effect`.

**Solution:**
```python
# Incorrect
side_effect=["Google", "1", "Interview"]

# Correct
side_effect=["Google", "1", "Interview", ""]
```

The empty string simulates pressing Enter for the following prompt:

```python
input("\nPress enter >>>")
```

**Lesson:** Every `input()` call consumes one value from `side_effect`. Account for all input prompts in the execution path, including pauses that require pressing Enter.

---