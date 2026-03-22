# Inventory Management Array (Duplicate Zeros In-Place)

## Assignment Context

This project solves the interview-style inventory problem:

- Given an integer array `inventory`, every `0` (out-of-stock product) must be duplicated.
- Elements to the right are shifted in-place.
- The array length stays fixed, so overflowed elements are discarded.

Example:

- Input: `[4,0,1,3,0,2,5,0]`
- Output: `[4,0,0,1,3,0,0,2]`

## Solution Summary

The implementation is in `main.py` (`duplicate_zeros`).

Approach:

1. First pass: count how many zeros can be duplicated within bounds.
2. Special boundary handling: if a zero is exactly at the duplication limit, write one zero at the end.
3. Second pass (right to left): copy values and duplicate zeros safely without overwriting unread values.

Complexity:

- Time: `O(n)`
- Extra Space: `O(1)`

## Project Files

- `main.py`: algorithm implementation + sample run in `main()`.
- `test_main.py`: unittest suite with 6 presentation test cases.
- `solution_flowchart.mmd`: detailed Mermaid flowchart of the algorithm.
- `solution_flowchart_simple.mmd`: simplified presentation flowchart.

## How To Run

Run the sample demonstration:

```powershell
python .\main.py
```

Expected output:

```text
[4, 0, 0, 1, 3, 0, 0, 2]
[3, 2, 1]
```

## Unit Tests (Built-in unittest)

Run all tests:

```powershell
python -m unittest -v
```

### Normal Cases (3)

1. Example with multiple zeros  
	Input: `[4,0,1,3,0,2,5,0]`  
	Expected: `[4,0,0,1,3,0,0,2]`
2. No zeros (array unchanged)  
	Input: `[3,2,1]`  
	Expected: `[3,2,1]`
3. Single internal zero  
	Input: `[1,2,0,3,4]`  
	Expected: `[1,2,0,0,3]`

### Edge Cases (3)

1. Empty array  
	Input: `[]`  
	Expected: `[]`
2. All zeros  
	Input: `[0,0,0]`  
	Expected: `[0,0,0]`
3. Zero at last index  
	Input: `[1,2,3,0]`  
	Expected: `[1,2,3,0]`

### Verified Result

The suite was executed and all tests passed:

- Ran 6 tests
- Status: `OK`

## Flowcharts For Presentation

- Detailed flowchart: `solution_flowchart.mmd`
- Simplified flowchart: `solution_flowchart_simple.mmd`

Open either file in VS Code with Mermaid preview for presentation visuals.
