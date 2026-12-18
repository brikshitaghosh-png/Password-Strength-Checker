# Test cases

| No. | What I'm testing | Input | Expected output | Actual |
|---|---|---|---|---|
| 1 | Strong password | Blue-Kettle-Rain-47 | Length 19, 6/6, STRONG, no tips | Pass |
| 2 | Good but under 12 chars | Summer2024! | 5/6, STRONG, tip to make it 12+ chars | Pass |
| 3 | Common password | password123 | 0/6, WEAK, common list message | Pass |
| 4 | Too short | cat | WEAK, tips for length, uppercase, number, symbol | Pass |
| 5 | Empty input | (Enter) | "You didn't type anything" message | Pass |
| 6 | Missing file | common_passwords.txt renamed | Error message, exit code 1 | Pass |
