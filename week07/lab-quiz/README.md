## Test & Change Note
- **Test:** Ran the `sell` command with product code `p01` (lowercase) and tried selling `50` units while the available stock was `20`.
- **Change after testing:** Added `.strip().upper()` to product code inputs so lowercase inputs like `p01` match the dictionary keys, and added a stock limit check inside `sell_item()` to prevent negative stock values.