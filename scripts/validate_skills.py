import pathlib, re, sys
root=pathlib.Path("skills")
errors=[]
for d in sorted(root.iterdir()):
    if not d.is_dir(): continue
    f=d/"SKILL.md"
    if not f.exists(): errors.append(f"{d.name}: missing SKILL.md"); continue
    t=f.read_text(encoding="utf-8")
    m=re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---",t)
    if not m: errors.append(f"{d.name}: bad frontmatter"); continue
    if m.group(1)!=d.name: errors.append(f"{d.name}: name mismatch {m.group(1)}")
    if "claude" in m.group(1) or "anthropic" in m.group(1): errors.append(f"{d.name}: forbidden name")
print("\n".join(errors) if errors else f"OK: {len(list(root.iterdir()))} skills valid")
sys.exit(1 if errors else 0)
