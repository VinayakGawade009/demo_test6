# Test Repository for VicRaptors

This repository contains intentional bugs to test the autonomous CI/CD repair system.

## Intentional Bugs

### calculator.py
- **Line 3**: Missing colon after function definition (SYNTAX)
- **Line 11**: Missing colon after if statement (SYNTAX)

### validator.py
- **Line 8**: Missing import for 're' module (IMPORT)
- **Line 18**: Type error - concatenating string and int (TYPE_ERROR)

### utils.py
- **Line 6**: Incorrect indentation (INDENTATION)
- **Line 14**: Extra indentation (INDENTATION)

## Expected Behavior

When the VicRaptors system processes this repository:
1. Stage 0 should detect all test failures
2. Agent 1 should identify and prioritize the bugs
3. Agent 2 should generate fixes using OpenAI

## Running Tests Locally

```bash
pytest tests/ -v
```

All tests will fail due to the intentional bugs above.
