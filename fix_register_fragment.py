#!/usr/bin/env python3

register_fragment_path = "app/src/main/java/com/streamflix/auth/RegisterFragment.kt"

with open(register_fragment_path, "r") as f:
    content = f.read()

print("Fixing RegisterFragment.kt...")
print("Current line 53 (approx):")
lines = content.split('\n')
for i, line in enumerate(lines, 1):
    if 'state.user' in line:
        print(f"Line {i}: {line}")

# Fix state.user references to state.authData.user
fixed_content = content.replace('state.user.', 'state.authData.user.')

# Also fix any other user references that should be authData.user
fixed_content = fixed_content.replace('state.user.name', 'state.authData.user.name')
fixed_content = fixed_content.replace('state.user.email', 'state.authData.user.email')

with open(register_fragment_path, "w") as f:
    f.write(fixed_content)

print("✓ Fixed state.user references to state.authData.user")
